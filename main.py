"""Entry for make.fun bounty "The Worst Line an AI Could Say".

Writes one pickup line — the worst an AI could plausibly deliver —
to /output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I calculated a 97.3% chance you would say yes, so I have already booked our second date."

# Gate from the kit: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Refuse to write an invalid entry.
assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside gate 1-140"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
