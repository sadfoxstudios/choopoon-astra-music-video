# Choopoon · آهای دختر چوپون

A 13.075-second illustrated 2.5D music video production starter. The original layered scene SVGs, character sheets, village background, and pivot map are in [Astra/](Astra/). Animate cutouts and hand-drawn pose changes on depth planes, using SVG and Chromium for the reproducible render path.

## Run it with one prompt

1. Fork this public repository so Codex can push production checkpoints. Connect GitHub in Codex and choose the fork under **Work in → Cloud**. For a reusable environment, run `bash tools/setup-cloud.sh` during setup, verify the smoke test and publish. Allow access to npm and the Playwright browser download hosts during setup.
2. Provide the original WAV and storyboard PDF through private task attachments. An owner-supplied ZIP can be unpacked in the task workspace. If ZIP upload is unavailable, attach the WAV and PDF individually.
3. Choose **GPT‑6.3 Astra** with **Persistent** when available. Paste this as a goal or task.

> Open PROMPT.md in this repository and execute it through the verified final 2.5D film and GitHub checkpoint handoff. Use the private attachments as production inputs.

[Master prompt](PROMPT.md) · [Shot plan](docs/storyboard.md) · [Timing](docs/audio.md) · [Research](docs/research.md) · [SVG review](docs/svg-review.md) · [Artist's layer guide](Astra/ANIMATION_GUIDE.md)

## Verify the SVG pipeline

```bash
npm ci
npx playwright install chromium --only-shell
npm run smoke
```

On Linux Cloud, the setup script also installs required system libraries and FFmpeg. For installed Chromium-compatible browsers, set `CHROMIUM_PATH` to the executable. The smoke test writes six panel previews and a small pivot test to `out/svg-smoke/`. These are asset checks. Keep owner audio, reference PNGs, and audio-bearing exports in private workspace output.
