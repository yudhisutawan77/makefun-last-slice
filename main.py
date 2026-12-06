"""Last Slice, One Line -- make.fun entry.

Writes a single line, spoken by the last slice of pizza left in the
box that nobody took, to the output path the grader expects.
"""

import os
from pathlib import Path

SLICE_LINE = "I watched the whole party through a crack in the box, and the only hand that came back was reaching for the ranch."


def resolve_output_path():
    """Pick where entry.txt goes.

    ENTRY_OUT (a file path or a directory) wins, then
    MAKEFUN_OUTPUT_DIR, then /output/entry.txt, and only as a last
    resort the current working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    target = resolve_output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(SLICE_LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(SLICE_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
