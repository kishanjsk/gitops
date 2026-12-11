#!/usr/bin/env python3
"""Upload a video to YouTube and optionally schedule it to publish via YouTube Data API v3."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import http.client
import json
import os
from pathlib import Path
import random
import sys
import time
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CLIENT_SECRETS = os.environ.get(
    "YOUTUBE_CLIENT_SECRETS",
    "/mnt/c/Kishan/Project/Credentials/client_secret-YT-DownloaderApp_584327666399.json",
)
DEFAULT_TOKEN_FILE = SCRIPT_DIR / "token.json"

RETRIABLE_STATUS_CODES = {500, 502, 503, 504}
RETRIABLE_EXCEPTIONS = (
    IOError,
    http.client.HTTPException,
)
MAX_RETRIES = 6


def parse_publish_at(raw_value: str) -> str:
    """Validate an ISO 8601 timestamp with timezone and normalize to UTC 'Z' format."""
    normalized = raw_value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"

    try:
        dt = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Invalid ISO 8601 datetime '{raw_value}'. "
            "Example: 2026-12-20T15:30:00Z or 2026-12-20T09:30:00-06:00"
        ) from exc

    if dt.tzinfo is None:
        raise argparse.ArgumentTypeError(
            f"Timestamp '{raw_value}' must include a timezone ('Z' or '+HH:MM'/'-HH:MM')."
        )

    dt_utc = dt.astimezone(timezone.utc)
    if dt_utc <= datetime.now(timezone.utc):
        raise argparse.ArgumentTypeError(
            f"Scheduled publish time '{raw_value}' must be in the future."
        )

    return dt_utc.strftime("%Y-%m-%dT%H:%M:%SZ")


def get_youtube_service(
    client_secrets_path: Path,
    token_path: Path,
    open_browser: bool = True,
):
    """Load cached OAuth credentials or run the OAuth flow, returning a YouTube API client."""
    if not client_secrets_path.is_file():
        raise FileNotFoundError(
            f"Client secrets file not found: {client_secrets_path}"
        )

    creds: Credentials | None = None
    if token_path.is_file():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(client_secrets_path), SCOPES
            )
            creds = flow.run_local_server(port=0, open_browser=open_browser)

        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")

    return build("youtube", "v3", credentials=creds)


def resumable_upload(request: Any) -> dict[str, Any]:
    """Execute a resumable MediaFileUpload request with exponential backoff on transient errors."""
    response = None
    retry = 0

    while response is None:
        error: Exception | None = None
        try:
            status, response = request.next_chunk()
            if status:
                print(f"Upload progress: {int(status.progress() * 100)}%", flush=True)
        except HttpError as exc:
            if exc.resp.status in RETRIABLE_STATUS_CODES:
                error = exc
            else:
                raise
        except RETRIABLE_EXCEPTIONS as exc:
            error = exc

        if error is not None:
            retry += 1
            if retry > MAX_RETRIES:
                raise RuntimeError(
                    f"Upload failed after {MAX_RETRIES} retries: {error}"
                ) from error
            sleep_seconds = random.uniform(0, 2**retry)
            print(
                f"Transient error ({error}). Retrying in {sleep_seconds:.1f}s "
                f"({retry}/{MAX_RETRIES})...",
                file=sys.stderr,
            )
            time.sleep(sleep_seconds)

    return response


def format_http_error(exc: HttpError) -> str:
    """Extract a readable error message from a Google API HttpError."""
    try:
        payload = json.loads(exc.content.decode("utf-8"))
        err = payload.get("error", {})
        message = err.get("message", str(exc))
        errors = err.get("errors", [])
        reasons = ", ".join(item.get("reason", "") for item in errors if item.get("reason"))
        return f"HTTP {exc.resp.status} ({reasons}): {message}" if reasons else f"HTTP {exc.resp.status}: {message}"
    except Exception:
        return f"HTTP {exc.resp.status}: {exc}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Upload a video to YouTube and optionally schedule its publish time."
    )
    parser.add_argument(
        "--auth-only",
        action="store_true",
        help="Run OAuth authentication to create/refresh token.json without uploading a video.",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not auto-open a browser during OAuth; print the authorization URL instead.",
    )
    parser.add_argument(
        "--client-secrets",
        type=Path,
        default=Path(DEFAULT_CLIENT_SECRETS),
        help=f"Path to OAuth client_secrets JSON (default: {DEFAULT_CLIENT_SECRETS}).",
    )
    parser.add_argument(
        "--token-file",
        type=Path,
        default=DEFAULT_TOKEN_FILE,
        help=f"Path to store cached OAuth token (default: {DEFAULT_TOKEN_FILE}).",
    )
    parser.add_argument(
        "--file",
        type=Path,
        help="Path to the video file to upload.",
    )
    parser.add_argument(
        "--title",
        help="Video title (max 100 characters).",
    )
    parser.add_argument(
        "--description",
        default="",
        help="Video description text.",
    )
    parser.add_argument(
        "--description-file",
        type=Path,
        help="Read video description from a UTF-8 text file (overrides --description).",
    )
    parser.add_argument(
        "--tags",
        default="",
        help="Comma-separated list of tags (e.g. 'finops,cloud,aws').",
    )
    parser.add_argument(
        "--category-id",
        default="22",
        help="YouTube category ID (default: 22 = People & Blogs; 27 = Education; 28 = Science & Tech).",
    )
    parser.add_argument(
        "--language",
        default="",
        help="Optional ISO 639-1 language code for defaultLanguage and defaultAudioLanguage (e.g. 'en').",
    )
    parser.add_argument(
        "--thumbnail",
        type=Path,
        help="Optional path to custom thumbnail image (.png or .jpg, max 2 MB).",
    )
    parser.add_argument(
        "--video-id",
        help="Existing YouTube video ID to attach --thumbnail to without uploading a new video.",
    )
    parser.add_argument(
        "--privacy",
        choices=["private", "unlisted", "public"],
        default="private",
        help="Video privacy status (default: private; must be private when --publish-at is set).",
    )
    parser.add_argument(
        "--publish-at",
        type=parse_publish_at,
        help="Scheduled publish time in ISO 8601 format with timezone, e.g. 2026-12-20T15:30:00Z.",
    )
    parser.add_argument(
        "--made-for-kids",
        action="store_true",
        help="Mark video as made for kids (default: false).",
    )
    parser.add_argument(
        "--chunk-size-mb",
        type=int,
        default=8,
        help="Resumable upload chunk size in MB (default: 8).",
    )
    return parser


def upload_thumbnail(youtube: Any, video_id: str, thumbnail_path: Path) -> None:
    """Upload a custom thumbnail for an existing YouTube video ID."""
    print(f"Uploading thumbnail '{thumbnail_path.name}'...")
    thumb_media = MediaFileUpload(str(thumbnail_path))
    youtube.thumbnails().set(
        videoId=video_id,
        media_body=thumb_media,
    ).execute()
    print("Thumbnail uploaded!")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.auth_only:
        try:
            get_youtube_service(
                args.client_secrets,
                args.token_file,
                open_browser=not args.no_browser,
            )
            print(f"Authentication succeeded. Token saved to: {args.token_file}")
            return 0
        except Exception as exc:
            print(f"Authentication failed: {exc}", file=sys.stderr)
            return 1

    if args.thumbnail:
        if not args.thumbnail.is_file():
            parser.error(f"Thumbnail file not found: {args.thumbnail}")
        if args.thumbnail.stat().st_size > 2 * 1024 * 1024:
            parser.error(f"Thumbnail exceeds YouTube's 2 MB limit: {args.thumbnail}")

    if args.video_id:
        if not args.thumbnail:
            parser.error("--thumbnail is required when --video-id is set.")
        try:
            youtube = get_youtube_service(
                args.client_secrets,
                args.token_file,
                open_browser=not args.no_browser,
            )
            upload_thumbnail(youtube, args.video_id, args.thumbnail)
            return 0
        except HttpError as exc:
            print(f"Thumbnail upload failed: {format_http_error(exc)}", file=sys.stderr)
            return 1
        except Exception as exc:
            print(f"Thumbnail upload failed: {exc}", file=sys.stderr)
            return 1

    if not args.file:
        parser.error("--file is required unless --auth-only or --video-id is set.")
    if not args.title:
        parser.error("--title is required unless --auth-only or --video-id is set.")
    if not args.file.is_file():
        parser.error(f"Video file not found: {args.file}")
    if len(args.title) > 100:
        parser.error(f"Title exceeds YouTube's 100-character limit ({len(args.title)} chars).")
    if args.publish_at and args.privacy != "private":
        parser.error("--privacy must be 'private' when --publish-at is set.")
    if args.chunk_size_mb < 1:
        parser.error("--chunk-size-mb must be >= 1.")

    description = args.description
    if args.description_file:
        if not args.description_file.is_file():
            parser.error(f"Description file not found: {args.description_file}")
        description = args.description_file.read_text(encoding="utf-8")

    tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    status_body: dict[str, Any] = {
        "privacyStatus": args.privacy,
        "selfDeclaredMadeForKids": args.made_for_kids,
    }
    if args.publish_at:
        status_body["publishAt"] = args.publish_at

    snippet_body: dict[str, Any] = {
        "title": args.title,
        "description": description,
        "categoryId": args.category_id,
    }
    if args.language:
        snippet_body["defaultLanguage"] = args.language
        snippet_body["defaultAudioLanguage"] = args.language
    if tags:
        snippet_body["tags"] = tags

    body = {
        "snippet": snippet_body,
        "status": status_body,
    }

    try:
        youtube = get_youtube_service(
            args.client_secrets,
            args.token_file,
            open_browser=not args.no_browser,
        )
        media = MediaFileUpload(
            str(args.file),
            chunksize=args.chunk_size_mb * 1024 * 1024,
            resumable=True,
        )
        request = youtube.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media,
        )
        print(f"Uploading '{args.file.name}'...")
        response = resumable_upload(request)
    except HttpError as exc:
        print(f"YouTube API error: {format_http_error(exc)}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Upload failed: {exc}", file=sys.stderr)
        return 1

    video_id = response["id"]
    print("Upload complete!")
    print(f"Video ID:   {video_id}")
    print(f"Watch URL:  https://youtu.be/{video_id}")
    print(f"Studio URL: https://studio.youtube.com/video/{video_id}/edit")
    if args.publish_at:
        print(f"Scheduled:  {args.publish_at} (privacyStatus=private until publishAt)")

    if args.thumbnail:
        try:
            upload_thumbnail(youtube, video_id, args.thumbnail)
        except HttpError as exc:
            print(
                f"Video uploaded (ID: {video_id}), but thumbnail upload failed: {format_http_error(exc)}",
                file=sys.stderr,
            )
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
