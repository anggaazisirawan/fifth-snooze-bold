"""The alarm clock texts back after the fifth snooze.

It is not angry. It has simply informed the meeting, the cold floor
and the blanket, and they are all waiting downstairs like relatives.
"""

import os

SNOOZE_COUNT = 5
MAX_CHARS = 139  # brief says under 140

LINE = (
    "Fifth snooze. Bold. I have told your 9 a.m. meeting, your cold "
    "floor, and the blanket you swore you'd leave. They are all waiting for you."
)


def verify(line):
    problems = []
    if len(line) > MAX_CHARS:
        problems.append(f"too long: {len(line)}")
    if "\n" in line:
        problems.append("not one line")
    return problems


def main():
    issues = verify(LINE)
    if issues:
        raise SystemExit("; ".join(issues))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode() + b"\n")
    with open(path, "rb") as fh:
        assert fh.read().decode().rstrip("\n") == LINE
    print(f"snooze {SNOOZE_COUNT} answered in {len(LINE)} characters")


if __name__ == "__main__":
    main()
