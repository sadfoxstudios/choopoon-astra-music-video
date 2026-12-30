---
name: shot-finishing
description: Compose the supplied SVG shot art as a multiplane 2.5D scene, render deterministic frames, and verify the Choopoon edit and audio.
---

1. Keep each SVG document isolated. Preserve its definitions, clips, viewBox, layer IDs and paint order. Sort depth and mask overlap deliberately. Build overscan or paint exposed layers where parallax reveals holes.
2. Use purposeful camera moves and independently paced background details. Keep rooftop and bridge eyelines, lighting, and scale coherent. Compare panels 5 and 6 against the same animated camera at their corresponding frames.
3. Check rendering from a fresh checkout. Render numbered lossless frames by explicit time, with restartable ranges and a low-resolution review copy. Use FFmpeg for the cut and private WAV mux.
4. Watch the full cut with audio, then use dense frame strips to diagnose contacts or exposure changes. Follow PROMPT.md for the technical and Git review gates.
