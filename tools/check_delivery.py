"""Check the technical specs of a private muxed delivery."""
import argparse
from fractions import Fraction
import json
import subprocess


def probe(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path],
        check=True, capture_output=True, text=True,
    )
    return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film")
    parser.add_argument("source_wav")
    args = parser.parse_args()
    film = probe(args.film)
    streams = film["streams"]
    video = [stream for stream in streams if stream["codec_type"] == "video"]
    audio = [stream for stream in streams if stream["codec_type"] == "audio"]
    if len(video) != 1 or len(audio) != 1 or len(streams) != 2:
        parser.error("Expected one video stream and one audio stream")
    picture = video[0]
    soundtrack = audio[0]
    source_duration = float(probe(args.source_wav)["format"]["duration"])
    film_duration = float(film["format"]["duration"])
    rate = Fraction(picture["avg_frame_rate"])
    square_pixels = picture.get("sample_aspect_ratio") in (None, "1:1", "N/A")
    failures = [
        label for passed, label in [
            ((picture["width"], picture["height"]) == (1920, 1080) and square_pixels,
             "expected 1920×1080 with square pixels"),
            (rate == 60, "expected 60 fps"),
            (picture["codec_name"] == "h264" and picture["pix_fmt"] == "yuv420p",
             "expected H.264 yuv420p"),
            (soundtrack["codec_name"] == "aac", "expected AAC"),
            (abs(film_duration - source_duration) <= 1 / 60 + 0.001,
             "container duration differs from the source WAV by more than one frame"),
            (abs(float(soundtrack.get("duration", film_duration)) - source_duration)
             <= 1 / 60 + 0.001, "audio stream duration differs from the source WAV"),
        ] if not passed
    ]
    if failures:
        parser.error("; ".join(failures))
    print(f"PASS: 1920×1080 {rate} fps, H.264/AAC, {film_duration:.6f} s")


if __name__ == "__main__":
    main()
