# Choopoon · آهای دختر چوپون

A Codex Cloud production starter for a 13.075-second, 16:9 animated music video. The storyboard calls for five shots and six key poses, ending on a continuous seated dance and a wink. This repository contains the production brief, timing, agent skills, starter assets, and rendering checks.

## Run it with one prompt

1. Fork this public repo into your GitHub account so Codex can push checkpoints. Connect GitHub in Codex and select your fork in **Work in → Cloud**. For a reusable environment, let Codex run `bash tools/setup-cloud.sh` during environment setup, then publish the environment. Allow `download.blender.org` during setup for the pinned Linux build if Blender is missing.
2. Attach the owner-supplied WAV and storyboard PDF to the task, or attach the private inputs ZIP and ask Codex to unpack it in the task workspace. Keep those files out of the fork. If your Cloud attachment surface rejects a ZIP, attach the two files individually or put them in the task workspace through your authorized private file connection.
3. Choose **GPT‑6.3 Astra** if available. Use **Persistent** when your surface offers it. In a goal-enabled surface, submit the line below as the goal. The same line works as a regular task prompt.

> Open PROMPT.md in this repository and execute it through the verified final film and GitHub checkpoint handoff. Use the private attachments as production inputs.

[Master prompt](PROMPT.md) · [Shot plan](docs/storyboard.md) · [Timing](docs/audio.md) · [Research](docs/research.md) · [Asset sources](assets/SOURCES.md)

## Local smoke test

Run this from the checkout with Blender 5.2 and FFmpeg on PATH, or run the setup script first on Debian/Ubuntu Cloud and add the printed Blender directory to PATH.

```bash
blender -b --factory-startup --python-exit-code 1 --python tools/rig_smoke.py
ffprobe -version
```

The smoke test writes an editable rig study and a still to `out/`. After production, run `python3 tools/check_delivery.py out/choopoon.mp4 private-inputs/song.wav` against the real export. The final film and any audio-bearing previews belong in private task output unless separately cleared for public distribution. A public fork can carry production scripts, notes, redistributable assets, and evidence cleared for public sharing.
