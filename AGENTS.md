# Choopoon production

- Follow [PROMPT.md](PROMPT.md) for scope, acceptance gates, and Git checkpoints. The production medium is illustrated 2.5D cutout animation built from the existing SVGs.
- Read [the asset guide](Astra/ANIMATION_GUIDE.md), [the shot plan](docs/storyboard.md), [audio timing](docs/audio.md), and both skills in `.agents/skills/`.
- Protect the supplied artwork. Keep original SVGs byte-for-byte, and put repairs and animated derivatives in new source paths. Keep one isolated SVG scene document per shot. Preserve local IDs, clips and definitions.
- Stage specific files. Keep the original WAV and PDF, private reference crops, audio-bearing exports, secrets and render caches out of public Git history.
- Work on the user's writable fork or a branch they authorize. Keep local checkpoint commits if remote writes fail. Never force-push.
