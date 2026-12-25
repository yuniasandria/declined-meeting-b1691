#!/usr/bin/env python3
"""World prediction entry: calendar declining meetings by 2030."""

import os

OUTPUT = "By 2030, your calendar will decline meetings for you, then book a 30-minute sync to explain why you needed the time."
MAX_LENGTH = 180

assert len(OUTPUT) <= MAX_LENGTH, f"Output exceeds {MAX_LENGTH} chars: {len(OUTPUT)}"


def get_output_path():
    """Determine output path from ENTRY_OUT or default."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        # If it's a directory or has no .txt suffix, write entry.txt inside
        if os.path.isdir(entry_out) or not entry_out.endswith(".txt"):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    return "/output/entry.txt"


def main():
    output_path = get_output_path()
    parent_dir = os.path.dirname(output_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(OUTPUT + "\n")


if __name__ == "__main__":
    main()
