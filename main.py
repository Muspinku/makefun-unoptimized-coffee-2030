"""Unoptimized Coffee, Human Barista — a 2030 world prediction.

Writes the single plain-text prediction entered in the make.fun
"Funniest One-Line World Prediction for 2030" contest to
/output/entry.txt. The joke is also the forecast: once every cafe
is an app, a queue, and a pickup shelf, the slow shop where a
person still asks your name becomes the luxury product. People
will not pay extra for the coffee. They will pay extra for the
friction — the small talk, the misheard name, the human barista
who remembers both.
"""

import os

PREDICTION = (
    "In 2030, people will pay extra for “unoptimized” coffee shops "
    "that still force you to talk to a human barista."
)

MAX_CHARS = 180


def verify(line: str) -> str:
    """Guard the contest format: one line, at most 180 characters.

    The line must stay clean copy — no edge whitespace, no doubled
    spaces, no line breaks — and it must keep its two load-bearing
    details: the year it predicts (2030) and the human barista the
    whole joke turns on. The curly quotes around "unoptimized" are
    part of the entered text and are checked, not normalised away.
    """
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line == line.strip(), "prediction has edge whitespace"
    assert "  " not in line, "prediction has a doubled space"
    assert "\n" not in line and "\r" not in line and "\t" not in line
    assert line.startswith("In 2030,"), "prediction must name its year"
    assert "“unoptimized”" in line, "curly quotes must survive intact"
    assert "human barista" in line, "the barista is the punchline"
    assert line.endswith("."), "prediction must land as a full sentence"
    return line


def report(line: str) -> str:
    """Summarise the entry against the limit, for the run log.

    Economy is part of the judging, so the log states how much of
    the 180-character budget the line spends and how much it leaves
    unspent — headroom kept is punchline density earned.
    """
    words = len(line.split())
    headroom = MAX_CHARS - len(line)
    return (
        f"entry.txt written: {len(line)}/{MAX_CHARS} chars, "
        f"{words} words, {headroom} chars of headroom, one line"
    )


def main() -> None:
    line = verify(PREDICTION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(report(line))


if __name__ == "__main__":
    main()
