"""A single late-night fridge joke, written to the output file.

The whole entry is one sentence: a thirsty midnight trip to the fridge
turns into an ambush by leftovers who have clearly been comparing notes
about their owner's visiting habits. The script simply places that line,
exactly as written, into ``entry.txt`` inside the directory named by the
``OUTPUT_DIR`` environment variable, falling back to ``/output`` when the
variable is not set. The destination directory is created first so the
program works in a fresh environment with no preparation.
"""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight for water, but the leftovers were "
    "holding an intervention with a tiny sign that read, "
    "'He only visits when he's emotionally unavailable'."
)


def write_entry(output_dir: Path) -> Path:
    """Create ``output_dir`` if needed and write the joke line into it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
