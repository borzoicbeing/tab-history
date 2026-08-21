#!/usr/bin/env python3
"""Record demo.html via Playwright so OS overlays stay out of the video."""

from pathlib import Path
import subprocess
import time
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
YOUTUBE = Path(__file__).resolve().parent
AUDIO = YOUTUBE / "audio" / "narration.m4a"
OUT = Path("/opt/cursor/artifacts/tab-history-howto.mp4")


def audio_duration():
    return float(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(AUDIO),
            ],
            text=True,
        ).strip()
    )


def main():
    duration = audio_duration()
    server = subprocess.Popen(
        ["python3", "-m", "http.server", "8765", "--bind", "127.0.0.1"],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(0.4)
    work = Path("/tmp/tab-history-pw-video")
    if work.exists():
        for leftover in work.glob("*"):
            leftover.unlink()
    else:
        work.mkdir(parents=True)

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True, args=["--disable-infobars"])
            context = browser.new_context(
                viewport={"width": 1920, "height": 1080},
                device_scale_factor=1,
                record_video_dir=str(work),
                record_video_size={"width": 1920, "height": 1080},
            )
            page = context.new_page()
            page.goto("http://127.0.0.1:8765/store/youtube/demo.html", wait_until="networkidle")
            page.wait_for_function("() => document.fonts.status === 'loaded'")
            page.wait_for_timeout(400)
            page.keyboard.press("Space")
            page.wait_for_timeout(int((duration + 0.6) * 1000))
            context.close()
            browser.close()

        videos = list(work.glob("*.webm"))
        if not videos:
            raise SystemExit("Playwright did not write a video")
        raw = videos[0]
        OUT.parent.mkdir(parents=True, exist_ok=True)
        # Drop the page-load lead-in so the timeline matches narration.m4a.
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-ss",
                "1.20",
                "-i",
                str(raw),
                "-i",
                str(AUDIO),
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "18",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-shortest",
                "-movflags",
                "+faststart",
                str(OUT),
            ],
            check=True,
        )
        print(f"Wrote {OUT}")
    finally:
        server.terminate()
        server.wait(timeout=3)


if __name__ == "__main__":
    main()
