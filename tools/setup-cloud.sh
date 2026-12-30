#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
apt=(apt-get)
if [[ "$(id -u)" != 0 ]]; then
  apt=(sudo -n apt-get)
fi
if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null || ! command -v pdftoppm >/dev/null; then
  "${apt[@]}" update
  "${apt[@]}" install -y --no-install-recommends ffmpeg poppler-utils
fi
npm ci
npx playwright install chromium --with-deps --only-shell
npm run smoke
