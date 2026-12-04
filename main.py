#!/usr/bin/env python3
"""The Late-for-Work Excuse - one-liner entry for make.fun.

The joke: a GPS normally optimises for speed, yet this one deliberately
takes the slow scenic route after seeing the worker's calendar — as if
the navigation itself is showing respect, or sympathy, for a day the
worker clearly dreads. The excuse is fresh because it blames the GPS's
judgement, not traffic, not an alarm clock, and not a flat tyre: the
machine looked at the day ahead and decided the driver deserved a
slower, kinder road in.

Writes the single line (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "My GPS said I'd arrive at 9, but then it saw my calendar and took the scenic route out of respect."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert len(LINE) == 98, f"expected 98 chars, got {len(LINE)}"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
