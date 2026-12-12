#!/usr/bin/env python3
"""Batch upload V01..V24 (or S01..S24) to YouTube as Private via upload_video.py helpers,
persisting uploaded Video IDs in uploaded_manifest.json and halting gracefully on quota limits.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

from upload_video import (
    DEFAULT_CLIENT_SECRETS,
    DEFAULT_TOKEN_FILE,
    format_http_error,
    get_youtube_service,
    resumable_upload,
    upload_thumbnail,
)

SCRIPT_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = SCRIPT_DIR / "uploaded_manifest.json"
YT_MARKETING_DIR = Path("/mnt/c/Kishan/Project/GitOps/GitOps-Repo/marketing/youtube")


def parse_upload_sheet(path: Path) -> tuple[str, str, list[str]]:
    raw = path.read_text(encoding="utf-8")
    m_title = re.search(r"=== TITLE ===\n(.+?)\n\n=== DESCRIPTION ===", raw, re.S)
    m_desc = re.search(r"=== DESCRIPTION ===\n([\s\S]*?)\n\n=== TAGS ===", raw)
    m_tags = re.search(r"=== TAGS ===\n(.+?)(?:\n\n===|\Z)", raw, re.S)
    if not (m_title and m_desc):
        raise ValueError(f"Unexpected upload sheet format in {path}")
    title = m_title.group(1).strip()
    if len(title) > 100:
        title = title[:97].rstrip() + "..."
    description = m_desc.group(1).strip()
    tags = [t.strip() for t in (m_tags.group(1).split(",") if m_tags else []) if t.strip()]
    return title, description, tags


def load_manifest() -> dict:
    if MANIFEST_PATH.is_file():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"videos": {}, "shorts": {}}


def save_manifest(data: dict) -> None:
    MANIFEST_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def collect_items(kind: str, ids: list[str] | None) -> list[dict]:
    items = []
    if kind == "shorts":
        up_dir = YT_MARKETING_DIR / "upload" / "shorts"
        render_dir = YT_MARKETING_DIR / "rendered" / "shorts"
        thumb_dir = YT_MARKETING_DIR / "thumbnails" / "shorts"
        pattern = "S[0-9][0-9]-upload.txt"
    else:
        up_dir = YT_MARKETING_DIR / "upload"
        render_dir = YT_MARKETING_DIR / "rendered"
        thumb_dir = YT_MARKETING_DIR / "thumbnails"
        pattern = "V[0-9][0-9]-upload.txt"

    for p in sorted(up_dir.glob(pattern)):
        vid = p.name[:3]
        if ids and vid not in set(ids):
            continue
        mp4s = [m for m in sorted(render_dir.glob(f"{vid}-*.mp4")) if "optionB" not in m.name]
        thumb = thumb_dir / f"{vid}.png"
        if len(mp4s) != 1 or not thumb.is_file():
            raise FileNotFoundError(f"Missing MP4 or thumbnail for {vid}: mp4s={mp4s}, thumb={thumb}")
        title, desc, tags = parse_upload_sheet(p)
        items.append({
            "id": vid,
            "mp4": mp4s[0],
            "thumb": thumb,
            "title": title,
            "description": desc,
            "tags": tags,
        })
    return items


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=["videos", "shorts"], default="videos")
    ap.add_argument("--ids", nargs="*", help="Subset IDs like V01 V02 or S01 S02")
    ap.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private")
    ap.add_argument("--category-id", default="28", help="28 = Science & Technology")
    ap.add_argument("--language", default="en")
    ap.add_argument("--max-uploads", type=int, default=24)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    items = collect_items(args.kind, args.ids)
    manifest = load_manifest()
    bucket = manifest.setdefault(args.kind, {})
    already = set(bucket.keys())
    pending = [it for it in items if it["id"] not in already]

    print(f"Total matching: {len(items)} | Already uploaded: {len(already)} | Pending: {len(pending)}")
    if args.dry_run:
        for it in pending[: args.max_uploads]:
            print(f"  WOULD UPLOAD {it['id']}: {it['mp4'].name} | title='{it['title']}' ({len(it['title'])} chars) | tags={len(it['tags'])}")
        return 0

    if not pending:
        print("All requested videos are already recorded in uploaded_manifest.json.")
        return 0

    youtube = get_youtube_service(Path(DEFAULT_CLIENT_SECRETS), DEFAULT_TOKEN_FILE, open_browser=False)

    uploaded_this_run = 0
    for it in pending[: args.max_uploads]:
        vid = it["id"]
        body = {
            "snippet": {
                "title": it["title"],
                "description": it["description"],
                "categoryId": args.category_id,
                "defaultLanguage": args.language,
                "defaultAudioLanguage": args.language,
                "tags": it["tags"],
            },
            "status": {
                "privacyStatus": args.privacy,
                "selfDeclaredMadeForKids": False,
            },
        }
        print(f"\n=== Uploading {vid}: {it['mp4'].name} ===", flush=True)
        media = MediaFileUpload(str(it["mp4"]), chunksize=8 * 1024 * 1024, resumable=True)
        try:
            req = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
            resp = resumable_upload(req)
        except HttpError as exc:
            err_msg = format_http_error(exc)
            print(f"Stopped on {vid}: {err_msg}", file=sys.stderr)
            if "quotaExceeded" in err_msg or "uploadLimitExceeded" in err_msg or exc.resp.status == 403:
                print(
                    f"\nYouTube API daily quota/limit reached after {uploaded_this_run} upload(s) this run "
                    f"({len(bucket)} total uploaded so far). Remaining: {[x['id'] for x in pending[uploaded_this_run:]]}",
                    flush=True,
                )
                return 0
            return 1

        yt_id = resp["id"]
        thumb_ok = False
        try:
            upload_thumbnail(youtube, yt_id, it["thumb"])
            thumb_ok = True
        except HttpError as exc:
            print(f"Uploaded {vid} ({yt_id}), thumbnail failed: {format_http_error(exc)}", file=sys.stderr)

        bucket[vid] = {
            "youtube_id": yt_id,
            "watch_url": f"https://youtu.be/{yt_id}",
            "studio_url": f"https://studio.youtube.com/video/{yt_id}/edit",
            "title": it["title"],
            "file": str(it["mp4"]),
            "thumbnail": str(it["thumb"]),
            "thumbnail_uploaded": thumb_ok,
            "privacy": args.privacy,
            "uploaded_at": datetime.now(timezone.utc).isoformat(),
        }
        save_manifest(manifest)
        uploaded_this_run += 1
        print(f"Saved {vid} -> https://youtu.be/{yt_id} (privacy={args.privacy}, thumb={thumb_ok})", flush=True)

    print(f"\nBatch finished cleanly: uploaded {uploaded_this_run} {args.kind[:-1]}(s). Total in manifest: {len(bucket)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
