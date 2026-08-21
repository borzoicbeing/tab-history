#!/usr/bin/env python3
"""Concatenate narration clips with the pauses used by demo.html."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
AUDIO = ROOT / "audio"
OUT = AUDIO / "narration.m4a"

# Seconds of silence before/between/after clips. Must match demo.html.
TIMELINE = [
    ("silence", 2.50),
    ("01_intro.mp3", None),
    ("silence", 0.70),
    ("02_problem.mp3", None),
    ("silence", 0.50),
    ("03_remember.mp3", None),
    ("silence", 0.60),
    ("04_back.mp3", None),
    ("silence", 0.50),
    ("05_forward.mp3", None),
    ("silence", 0.60),
    ("06_picker.mp3", None),
    ("silence", 0.40),
    ("07_nav.mp3", None),
    ("silence", 0.80),
    ("08_recap.mp3", None),
    ("silence", 0.60),
    ("09_outro.mp3", None),
    ("silence", 2.00),
]


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def to_wav(src: Path, dest: Path, duration=None):
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(src),
        "-ac",
        "1",
        "-ar",
        "24000",
        "-c:a",
        "pcm_s16le",
    ]
    if duration is not None:
        cmd.extend(["-t", f"{duration:.2f}"])
    cmd.append(str(dest))
    run(cmd)


def main():
    AUDIO.mkdir(parents=True, exist_ok=True)
    work = AUDIO / "_wav"
    work.mkdir(exist_ok=True)

    silence_src = work / "silence_src.wav"
    run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
        "-t", "3", "-c:a", "pcm_s16le", str(silence_src),
    ])

    lines = []
    for index, (name, duration) in enumerate(TIMELINE):
        dest = work / f"{index:02d}.wav"
        if name == "silence":
            to_wav(silence_src, dest, duration)
        else:
            to_wav(AUDIO / name, dest)
        lines.append(f"file '{dest}'")

    concat = work / "concat.txt"
    concat.write_text("\n".join(lines) + "\n")
    mixed = work / "mixed.wav"
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
        "-c", "copy", str(mixed),
    ])
    run([
        "ffmpeg", "-y", "-i", str(mixed),
        "-c:a", "aac", "-b:a", "192k", str(OUT),
    ])
    dur = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(OUT),
        ],
        text=True,
    ).strip()
    print(f"Wrote {OUT} ({float(dur):.2f}s)")


if __name__ == "__main__":
    main()
