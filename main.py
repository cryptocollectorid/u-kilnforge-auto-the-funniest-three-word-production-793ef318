"""Three-word production outage alert."""
import os
from pathlib import Path

ENTRY = "Intern Pushed Main (Friday, 4:59 p.m., with total confidence)"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
