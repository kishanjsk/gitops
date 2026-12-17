#!/usr/bin/env python3
"""Create and populate the 3 FinOpsAid playlists matching SOLUTION_GROUPS via YouTube Data API v3."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

from googleapiclient.errors import HttpError

from schedule_videos import DEFAULT_CLIENT_SECRETS, MANAGE_TOKEN_FILE, get_manage_service
from upload_video import format_http_error

SCRIPT_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = SCRIPT_DIR / "uploaded_manifest.json"

PLAYLIST_DEFS = [
    {
        "title": "Copilot & AI spend",
        "description": "Seats, AI credits, model choice, and the bill they add up to. Full written guides: https://finopsaid.com/solutions/",
        "video_ids": [f"V{i:02d}" for i in range(1, 15)],
    },
    {
        "title": "Actions & CI cost",
        "description": "Minutes, runners, allocation, and the workflows quietly burning both. Full written guides: https://finopsaid.com/solutions/",
        "video_ids": [f"V{i:02d}" for i in range(15, 19)],
    },
    {
        "title": "The FinOps practice",
        "description": "Attribution, unit economics, and fitting GitHub into cost management you already run. Full written guides: https://finopsaid.com/solutions/",
        "video_ids": [f"V{i:02d}" for i in range(19, 25)],
    },
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    videos = manifest.get("videos", {})

    if args.dry_run:
        for pdef in PLAYLIST_DEFS:
            print(f"Playlist '{pdef['title']}' ({len(pdef['video_ids'])} videos): {pdef['video_ids']}")
        return 0

    yt = get_manage_service(Path(DEFAULT_CLIENT_SECRETS), MANAGE_TOKEN_FILE)

    existing_resp = yt.playlists().list(part="snippet,status", mine=True, maxResults=50).execute()
    existing_by_title = {item["snippet"]["title"]: item for item in existing_resp.get("items", [])}

    playlists_manifest = manifest.setdefault("playlists", {})

    for pdef in PLAYLIST_DEFS:
        title = pdef["title"]
        just_created = False
        if title in existing_by_title:
            pl = existing_by_title[title]
            pl_id = pl["id"]
            print(f"Found existing playlist '{title}' ({pl_id})", flush=True)
        else:
            pl = yt.playlists().insert(
                part="snippet,status",
                body={
                    "snippet": {
                        "title": title,
                        "description": pdef["description"],
                        "defaultLanguage": "en",
                    },
                    "status": {"privacyStatus": "public"},
                },
            ).execute()
            pl_id = pl["id"]
            just_created = True
            print(f"Created playlist '{title}' ({pl_id})", flush=True)
            time.sleep(3.0)

        # Fetch existing items to stay idempotent (skip unnecessary list when freshly created)
        present_yt_ids: set[str] = set()
        if not just_created:
            page_token = None
            while True:
                items_resp = yt.playlistItems().list(
                    part="snippet", playlistId=pl_id, maxResults=50, pageToken=page_token
                ).execute()
                for item in items_resp.get("items", []):
                    present_yt_ids.add(item["snippet"]["resourceId"]["videoId"])
                page_token = items_resp.get("nextPageToken")
                if not page_token:
                    break

        added = 0
        for vid_key in pdef["video_ids"]:
            yt_id = videos[vid_key]["youtube_id"]
            if yt_id in present_yt_ids:
                print(f"  {vid_key} ({yt_id}) already in '{title}', skipping.")
                continue
            for attempt in range(1, 6):
                try:
                    yt.playlistItems().insert(
                        part="snippet",
                        body={
                            "snippet": {
                                "playlistId": pl_id,
                                "resourceId": {
                                    "kind": "youtube#video",
                                    "videoId": yt_id,
                                },
                            }
                        },
                    ).execute()
                    present_yt_ids.add(yt_id)
                    added += 1
                    print(f"  Added {vid_key} ({yt_id}) -> '{title}'", flush=True)
                    break
                except HttpError as exc:
                    if exc.resp.status in (404, 500, 503) and attempt < 5:
                        time.sleep(2.0 * attempt)
                        continue
                    print(f"Error adding {vid_key} ({yt_id}): {format_http_error(exc)}", file=sys.stderr)
                    return 1

        playlists_manifest[title] = {
            "playlist_id": pl_id,
            "url": f"https://www.youtube.com/playlist?list={pl_id}",
            "studio_url": f"https://studio.youtube.com/playlist/{pl_id}/videos",
            "video_ids": pdef["video_ids"],
            "item_count": len(present_yt_ids),
        }
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Playlist '{title}' synced: added {added}, total {len(present_yt_ids)} items.\n", flush=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
