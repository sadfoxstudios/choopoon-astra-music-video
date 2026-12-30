# Audio and synchronization

| Measurement | Result |
| --- | --- |
| Source format | Stereo WAV, 44,100 Hz, 32-bit floating-point PCM |
| Length | 576,602 samples per channel, 13.074875 s |
| Main pulse estimate | Approximately 110 BPM, 0.545 s per beat |
| Metrical clues | ~1.09 s strong recurrence, ~0.18 s subdivisions, consistent with a possible 6/8 feel |
| Phrasing | ~2.18 s across four main pulses. The board divides the excerpt into six of these spans. |
| Sample peak | −0.10 dBFS |
| Integrated loudness | −14.1 LUFS |
| True peak | Approximately 0.0 dBTP at FFmpeg's reported precision |

Tempo method: autocorrelation of positive log-magnitude STFT spectral flux. Whole-band and below-250 Hz measurements both found a ~0.544 s lag and a stronger ~1.09 s repetition. The ~2.18 s storyboard spacing independently fits a four-pulse count. The first detected prominent onset is near 0.04 s, so use the supplied storyboard clock for editing, and align performance onsets by ear and waveform. Meter and subdivision are interpretive. The board's wink cue is 12.55 s. Reach frame 753 at 60 fps and verify against the track.

Use original audio at its original start and rate. Video at 60 fps cannot represent the exact input length in whole frames. 785 frames yield 13.0833 s of image duration, less than one frame longer than the source. Verify the mux on playback and inspect compressed true peaks. Document any minimal delivery gain adjustment.
