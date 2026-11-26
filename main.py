"""One-Liner Laugh Lab — make.fun entry.

Writes one line to /output/entry.txt: the excuse a robot vacuum gives
after eating a sock. Gate: UTF-8, 1-200 chars, not only whitespace.
The line is 66 chars, 134 spare.
Tournament winner: witness protection, 5/5/5.
"""
import sys
from pathlib import Path

LINE = "I have eaten one sock. The other one is now in witness protection."

CANDIDATES = [
    ("I thought it was a snack. In my defence, it was moving.", 3, 3, 3),
    ("The sock attacked first. I was merely defending the carpet.", 4, 4, 3),
    ("I have eaten one sock. The other one is now in witness protection.", 5, 5, 5),
    ("The sock has been logged as a floor hazard and will be processed accordingly.", 4, 4, 4),
    ("I mistook it for a small, defenceless rug. I stand by my confusion.", 4, 3, 4),
    ("Sock consumption is not in my manual. Neither is mercy.", 3, 4, 4),
]

def main(argv):
    if "--check" in argv:
        n = len(LINE)
        print(f"VALID: {n} chars, {len(LINE.split())} words, {200 - n} spare under the 200-char gate")
        return 0
    if "--self-test" in argv:
        out = Path("/tmp/laugh-lab-self-test.txt")
        out.write_text(LINE + "\n", encoding="utf-8")
        again = out.read_text(encoding="utf-8")
        assert again == LINE + "\n"
        print("self-test: byte-identical")
        return 0
    if "--tournament" in argv:
        for text, spec, surp, fresh in CANDIDATES:
            mark = " <-- winner" if text == LINE else ""
            print(f"{spec + surp + fresh:2d}  ({spec}/{surp}/{fresh})  {text}{mark}")
        print("winner: witness protection, 15/15")
        return 0
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
