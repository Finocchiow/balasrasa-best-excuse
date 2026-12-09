"""Best Excuse Wins entry.

Writes one single-sentence excuse for missing a deadline to
/output/entry.txt (falling back to a local output/ folder).
"""

import os

LINE = (
    "I missed the deadline because I told my alarm 'five more minutes' "
    "and it believed me; we've been renegotiating ever since."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
