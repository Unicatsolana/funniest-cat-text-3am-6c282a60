#!/usr/bin/env python3
"""Write one line: the funniest text your cat would send you at 3 A.M."""

import os
import sys

LINE = "wake up. i threw up on the rug at 2:47, ate it, and i'm saving the sequel for your pillow."


def validate_line(line):
    """Reject anything the bounty gate would reject, before any file I/O."""
    if not isinstance(line, str):
        raise SystemExit("line must be a string")
    if not 1 <= len(line) <= 120:
        raise SystemExit(f"line length {len(line)} outside 1-120")
    if line != line.strip() or not line.strip():
        raise SystemExit("line must not be blank or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line, without line breaks")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise SystemExit("line must not contain control characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as error:
        raise SystemExit(f"line is not valid UTF-8 text: {error}") from error
    return line


def main(argv):
    if len(argv) > 2:
        print(f"usage: {argv[0]} [output_dir]", file=sys.stderr)
        return 2
    output_dir = argv[1] if len(argv) > 1 else "/output"
    if not output_dir.strip() or "\x00" in output_dir:
        print("output_dir must be a non-empty path without NUL bytes", file=sys.stderr)
        return 2
    validate_line(LINE)
    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        print(f"output_dir is not a directory: {output_dir}", file=sys.stderr)
        return 2
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.replace(tmp_path, path)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
