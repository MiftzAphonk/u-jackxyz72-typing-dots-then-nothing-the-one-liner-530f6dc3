"""make.fun entry: Typing Dots, Then Nothing: The One-Liner Contest.

Writes a single one-liner (1-140 characters) to /output/entry.txt when
/output exists, otherwise to output/entry.txt, atomically.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "Four minutes of typing dots, then nothing — either a confession "
    "died or he proofread 'ok' while I ate cold noodles straight from the pot."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"LINE must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if LINE != LINE.strip():
        raise ValueError("LINE must not have leading or trailing whitespace")

    if Path("/output").is_dir():
        target = Path("/output/entry.txt")
    else:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(LINE + "\n")
        os.chmod(tmp_name, 0o644)  # mkstemp is 0600; grader reads as another user
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    print(len(LINE))


if __name__ == "__main__":
    main()
