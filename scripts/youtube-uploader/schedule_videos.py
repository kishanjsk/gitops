#!/usr/bin/env python3
"""Schedule uploaded Private videos (V01..V24) on a 2x/week Tue/Thu cadence via YouTube Data API v3."""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from upload_video import DEFAULT_CLIENT_SECRETS, format_http_error

SCRIPT_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = SCRIPT_DIR / "uploaded_manifest.json"
MANAGE_TOKEN_FILE = SCRIPT_DIR / "token_manage.json"
MANAGE_SCOPES = [
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.upload",
]


def get_manage_service(client_secrets_path: Path, token_path: Path):
    if not client_secrets_path.is_file():
        raise FileNotFoundError(f"Client secrets file not found: {client_secrets_path}")
    creds: Credentials | None = None
    if token_path.is_file():
        creds = Credentials.from_authorized_user_file(str(token_path), MANAGE_SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(client_secrets_path), MANAGE_SCOPES)
            creds = flow.run_local_server(port=0, open_browser=False)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def next_slots(
    start_date_utc: datetime,
    count: int,
    weekdays: tuple[int, int] = (1, 3),
    hour: int = 14,
    minute: int = 30,
) -> list[str]:
    """Generate count future UTC ISO timestamps on the given weekday pair (e.g. Tue/Thu or Wed/Fri)."""
    slots: list[str] = []
    cur = start_date_utc.replace(hour=hour, minute=minute, second=0, microsecond=0)
    now = datetime.now(timezone.utc)
    while len(slots) < count:
        if cur.weekday() in weekdays and cur > now:
            slots.append(cur.strftime("%Y-%m-%dT%H:%M:%SZ"))
        cur += timedelta(days=1)
    return slots


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--auth-only", action="store_true", help="Authorize youtube management scope and save token_manage.json")
    ap.add_argument("--kind", choices=["videos", "shorts"], default="videos")
    ap.add_argument("--start-date", default="", help="Start date YYYY-MM-DD (UTC), defaults to today")
    ap.add_argument("--hour-utc", type=int, default=14)
    ap.add_argument("--minute-utc", type=int, default=30)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.auth_only:
        get_manage_service(Path(DEFAULT_CLIENT_SECRETS), MANAGE_TOKEN_FILE)
        print(f"Authorization succeeded! Saved management token to: {MANAGE_TOKEN_FILE}", flush=True)
        return 0

    if not MANIFEST_PATH.is_file():
        print(f"Manifest not found: {MANIFEST_PATH}", file=sys.stderr)
        return 1

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    bucket = manifest.get(args.kind, {})
    ids = sorted(bucket.keys())
    if not ids:
        print(f"No uploaded {args.kind} found in manifest.", file=sys.stderr)
        return 1

    start_dt = (
        datetime.fromisoformat(args.start_date).replace(tzinfo=timezone.utc)
        if args.start_date
        else datetime.now(timezone.utc)
    )
    weekdays = (2, 4) if args.kind == "shorts" else (1, 3)  # Wed/Fri for Shorts after Tue/Thu main videos
    slots = next_slots(start_dt, len(ids), weekdays, args.hour_utc, args.minute_utc)
    plan = list(zip(ids, slots))

    if args.dry_run:
        for vid, ts in plan:
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            print(f"{vid} ({bucket[vid]['youtube_id']}) -> {ts} ({dt.strftime('%a')}) | {bucket[vid]['title']}")
        return 0

    yt = get_manage_service(Path(DEFAULT_CLIENT_SECRETS), MANAGE_TOKEN_FILE)
    updated = 0
    for vid, ts in plan:
        entry = bucket[vid]
        if entry.get("scheduled_publish_at") == ts:
            print(f"{vid} already recorded as scheduled for {ts}, skipping.")
            continue
        yt_id = entry["youtube_id"]
        try:
            current = yt.videos().list(part="status", id=yt_id).execute()
            items = current.get("items", [])
            if not items:
                print(f"Warning: {vid} ({yt_id}) not returned by YouTube API", file=sys.stderr)
                continue
            status = items[0]["status"]
            if status.get("privacyStatus") == "public":
                print(f"{vid} ({yt_id}) is already public, skipping.")
                continue
            body = {
                "id": yt_id,
                "status": {
                    "privacyStatus": "private",
                    "publishAt": ts,
                    "selfDeclaredMadeForKids": status.get("selfDeclaredMadeForKids", False),
                },
            }
            resp = yt.videos().update(part="status", body=body).execute()
            confirmed_ts = resp.get("status", {}).get("publishAt", ts)
            entry["scheduled_publish_at"] = confirmed_ts
            manifest[args.kind][vid] = entry
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
            updated += 1
            print(f"Scheduled {vid} ({yt_id}) -> {confirmed_ts} | {entry['title']}", flush=True)
        except HttpError as exc:
            err = format_http_error(exc)
            print(f"Stopped on {vid} ({yt_id}): {err}", file=sys.stderr)
            return 1

    print(f"\nDone: scheduled {updated} {args.kind[:-1]}(s) across {len(plan)} slots.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
