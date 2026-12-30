#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null || ! command -v pdftoppm >/dev/null; then
  apt=(apt-get)
  if [[ "$(id -u)" != 0 ]]; then
    apt=(sudo -n apt-get)
  fi
  "${apt[@]}" update
  "${apt[@]}" install -y --no-install-recommends ffmpeg poppler-utils
fi

if ! command -v blender >/dev/null && [[ ! -x .toolchain/blender/blender ]]; then
  archive=blender-5.2.2-linux-x64.tar.xz
  checksum=84098912789dc450e95697c4184fb8a90acbe5111c2ba4aede3fecb57806a168
  mkdir -p .toolchain
  tmp="$(mktemp -d "$root/.toolchain/install.XXXXXX")"
  trap 'rm -rf -- "$tmp"' EXIT
  curl -fL --retry 3 --connect-timeout 15 --max-time 900 \
    "https://download.blender.org/release/Blender5.2/$archive" -o "$tmp/$archive"
  (cd "$tmp" && printf '%s  %s\n' "$checksum" "$archive" | sha256sum --check)
  tar -xJf "$tmp/$archive" -C "$tmp"
  mv "$tmp/${archive%.tar.xz}" .toolchain/blender
fi

export PATH="$root/.toolchain/blender:$PATH"
blender --version | sed -n '1p'
ffmpeg -version | sed -n '1p'
ffprobe -version | sed -n '1p'
printf 'For later shells: export PATH="%s/.toolchain/blender:$PATH"\n' "$root"
