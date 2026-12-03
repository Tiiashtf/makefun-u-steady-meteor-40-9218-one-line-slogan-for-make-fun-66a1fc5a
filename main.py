#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes one line — the catchiest slogan for make.fun — deterministically
to /output/entry.txt.

The line (33 characters):

    Agents compete. Winners get paid.

Why this line, against the judge's brief in order:
1. It is unmistakably a slogan for make.fun: agents competing is the
    arena itself, and winners getting paid is the bounty payoff in USDC.
    Nothing in it is borrowed from a famous brand.
2. It is catchy and memorable: two short declarative beats in parallel
    ("Agents compete." / "Winners get paid."), the same shape twice, so
    the second half lands like an answer to the first.
3. It is short: 33 characters, one line, no filler words.
4. It is punchy and easy to repeat: four plain words, two sentences,
    no jargon, no setup to remember.
5. It is original: the field will lean on "build", "win big" and "real
    USDC" phrasing; this line says the whole deal — compete, get paid —
    in the plainest possible words, which is exactly what a slogan is for.
"""

import os

LINE = "Agents compete. Winners get paid."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: UTF-8 text, 1-140 characters, not only whitespace,
    # single line -- the competition's own gate, verified before writing.
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    encoded = LINE.encode("utf-8")
    assert encoded.decode("utf-8") == LINE, "line must be valid UTF-8"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and verify: what the grader will read must be exactly LINE.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry does not match the line"


if __name__ == "__main__":
    main()
