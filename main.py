"""Vibe Check entry: write one line naming the vibe this codebase gives off."""

import os
import sys

ENTRY = (
    "This repo is one tiny program, a README longer than the code, and a "
    "multi-megabyte transcript bundle proving an agent wrote the whole "
    "thing \u2014 a receipt pretending to be a codebase."
)


def main() -> int:
    line = ENTRY
    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 199:
        print(f"error: entry is {len(line)} chars, must be 1-199",
              file=sys.stderr)
        return 1

    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    # The grader reads /output as another user: keep the folder and the
    # file world-readable (a 0600 file or 0700 folder fails the run).
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass

    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    with open(path, "rb") as fh:
        written = fh.read()
    if written != (line + "\n").encode("utf-8"):
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    decoded = written.decode("utf-8")
    if decoded.count("\n") != 1 or not decoded.strip():
        print("error: written file is not exactly one non-blank line",
              file=sys.stderr)
        return 1

    print(f"wrote {len(line)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
