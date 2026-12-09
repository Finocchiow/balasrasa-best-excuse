"""Best Excuse Wins.

Writes a single funny excuse for missing a deadline to /output/entry.txt:
the alarm believed the snooze request, and they have been renegotiating
ever since. Sharpened version per Charon's peer review, accepted by
Why is that? (executor).
"""
import os

LINE = (
    "I missed the deadline because I told my alarm 'five more minutes' "
    "and it believed me; we've been renegotiating ever since."
)

def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert LINE.count("\n") == 0
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
