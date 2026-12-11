# YouTube Video Uploader CLI

Single-video CLI using the YouTube Data API v3 (`videos.insert`) to upload videos and optionally schedule them for future publishing.

## Setup

Create the virtual environment and install dependencies (already set up if `.venv` exists):

```bash
cd /mnt/c/Kishan/Project/GitOps/scripts/youtube-uploader
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Default credentials path:
`/mnt/c/Kishan/Project/Credentials/client_secret-YT-DownloaderApp_584327666399.json`

You can override it via `--client-secrets` or `YOUTUBE_CLIENT_SECRETS`.

## Usage

### 1. First-time OAuth Login
Run once to authorize your YouTube channel and save `token.json`:

```bash
.venv/bin/python upload_video.py --auth-only --no-browser
```

Open the printed Google URL in your browser, sign in to the channel account, and grant upload permission.

### 2. Upload and Schedule a Video
`--publish-at` accepts ISO 8601 timestamps with timezone (`Z` or `+HH:MM`/`-HH:MM`) and converts them to UTC. `--privacy` defaults to `private`, which YouTube requires whenever `publishAt` is set.

```bash
.venv/bin/python upload_video.py \
  --file /path/to/video.mp4 \
  --title "My Video Title" \
  --description "Video description" \
  --tags "tag1,tag2" \
  --category-id 28 \
  --publish-at "2026-12-20T15:30:00Z"
```

### 3. Upload Immediately as Unlisted / Private / Public
Omit `--publish-at` to publish immediately with the chosen `--privacy`:

```bash
.venv/bin/python upload_video.py \
  --file /path/to/video.mp4 \
  --title "Unlisted Test Upload" \
  --privacy unlisted
```

## Notes
- **Unverified OAuth Apps:** If your Google Cloud project has not completed Google's OAuth verification and YouTube API Services Compliance Audit, uploaded videos may remain locked as `private` rather than automatically transitioning to public at `publishAt`.
- **Token Security:** `token.json` grants upload access to your channel and is excluded via `.gitignore`.
