#!/usr/bin/env python3
"""Last Words at 1 Percent — tournament winner (8 candidates, pairwise).

The phone's last words at 1% battery: it dies mid-confession, taking
three secrets only the phone knows to the grave — the 6 a.m. alarm still
on, the ex still unblocked, the Wi-Fi password. Concrete details +
instantly imaginable scenario + triple escalation ending in the punchline.
No charger-begging (the judge brief flags it as weak), no shock value.
"""

import os

ENTRY = (
    "1% left. Your 6 a.m. alarm is still on, your ex is still unblocked, "
    "and I'm taking the Wi-Fi password to the grave."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Local mirror, so the line can be checked without the grader sandbox.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()
