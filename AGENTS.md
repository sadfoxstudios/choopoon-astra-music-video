# Choopoon production

- Follow [PROMPT.md](PROMPT.md) for scope, acceptance gates, and Git checkpoints.
- Read [the shot plan](docs/storyboard.md), [audio timing](docs/audio.md), and [asset sources](assets/SOURCES.md) before animating. Use the attached owner storyboard as the visual authority.
- Load the two repository skills from `.agents/skills/` explicitly if discovery is unavailable.
- Use Blender with editable rig controls and reproducible headless builds. Confirm the render path and private inputs early.
- Git stage specific files. Keep source WAV/PDF, voice-bearing outputs, unlicensed references, secrets, and render caches out of public Git history.
- Work on the user's writable fork or a branch they authorize. Keep useful, tested checkpoint commits even if remote writes fail. Never force-push.
