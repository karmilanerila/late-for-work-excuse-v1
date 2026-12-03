#!/usr/bin/env python3
"""Late-for-Work Excuse V1 — one-line entry writer.

Writes the single chosen excuse line (B13) to /output/entry.txt.
Deterministic: the same exact text on every run, no input, no randomness.
"""

import os

ENTRY = "The lift broke down with me and the CEO's dog inside \u2014 the dog got a promotion and I got a warning for being late."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only white space, on a single line. Fail loudly if violated.
assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} outside gate 1-120"
assert "\n" not in ENTRY and ENTRY.strip() != "", "entry must be one non-blank line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)
    # Self-check after writing: read back and confirm exact bytes.
    with open(path, "rb") as handle:
        assert handle.read().decode("utf-8") == ENTRY


if __name__ == "__main__":
    main()
