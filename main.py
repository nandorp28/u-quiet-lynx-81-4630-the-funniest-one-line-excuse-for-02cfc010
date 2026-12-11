"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line -- the shipped excuse -- to entry.txt in the
output directory the harness provides (MAKEFUN_OUTPUT_DIR, else /output).

The line was chosen by duelling three rounds of candidates against the
top 10 of the nearest completed same-type final (Late Again: The
One-Line Excuse-Off, u-quick-wren-74-4139-..., resolved 10 Dec 2026,
3,079 entries) under this bounty's judge brief: one-line excuse for
being late first, then funnier, more human, more original, drier and
more specific. The shipped line won its round 6W-4L and carries the
top-5 elements 1 (8:30 timestamp), 2 (the pharmacist reacts -- reading
the prescription aloud), 3 (read aloud -> the whole queue knows), 5
(the sting lands in the final clause: why I can't sit down) and 6
(the speaker is implicated).
"""

import os

# The shipped line: 119 characters, one line, no trailing newline.
# A pharmacist reads the prescription aloud, so a private embarrassment
# becomes public knowledge -- the queue is the audience, and the sting
# is what the queue now knows, not what the pharmacist did.
LINE = (
    "Sorry I'm late \u2014 the pharmacist read my prescription aloud "
    "at 8:30, and the whole queue now knows why I can't sit down."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-120 chars,
    # exactly one line, not only whitespace.
    if not (1 <= len(LINE) <= 120):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-120")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be exactly one line")
    if LINE != LINE.strip():
        raise SystemExit("line must not start or end with whitespace")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    LINE.encode("utf-8")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
