#!/usr/bin/env python3
"""Reverse-engineer a reference Short with the kelano86/reverse-video repo.

Usage:
  python3 scripts/reverse_reference.py "<youtube-url>" <slug>

Expects the reverse-video repo + light venv at:
  ~/workspace/reverse-engineer/reverse-video-repo
  ~/workspace/reverse-engineer/.venv
(See SKILL.md section 1 for setup. Reference video/frames stay private
in teardowns/<slug>/work — never publish them.)
"""
import subprocess
import sys
from pathlib import Path

BASE = Path.home() / "workspace" / "reverse-engineer"
PY = BASE / ".venv" / "bin" / "python"
SCRIPTS = BASE / "reverse-video-repo" / "scripts"


def run(cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    url, slug = sys.argv[1], sys.argv[2]
    if not PY.exists() or not SCRIPTS.exists():
        raise SystemExit(
            "reverse-video repo/venv not found. Setup (SKILL.md section 1):\n"
            "  git clone https://github.com/kelano86/reverse-video "
            "~/workspace/reverse-engineer/reverse-video-repo\n"
            "  python3 -m venv ~/workspace/reverse-engineer/.venv\n"
            "  ~/workspace/reverse-engineer/.venv/bin/pip install "
            "numpy pillow opencv-python-headless faster-whisper yt-dlp"
        )
    work = BASE / "teardowns" / slug / "work"
    run([PY, "-I", SCRIPTS / "fetch.py", url, work])
    run([PY, "-I", SCRIPTS / "measure.py", work,
         "--stems", "off", "--ocr", "off", "--model", "tiny", "--lang", "en"])
    print(f"\nDone. Read: {work}/summary.md")
    print(f"Contact sheets: {work}/img/sheet_*.jpg")
    print("Then write teardown.md and update SKILL.md numbers if they moved.")


if __name__ == "__main__":
    main()
