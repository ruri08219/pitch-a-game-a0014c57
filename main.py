#!/usr/bin/env python3
"""Pitch a Game in One Line — writes the best pitch line to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os
import tempfile

ENTRY = "ECHO HARBOR: your lighthouse beam rewinds time, so each ship you save docks before it sank \u2014 until a captain begs you to let him drown."


def main():
    os.makedirs("/output", exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
