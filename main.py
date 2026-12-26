"""The Funniest One-Line Excuse for Being Late to Work — make.fun entry.

Candidates drafted (10), picked the meta one with the fastest turn:
1. alarm trial separation / snooze button in the divorce
2. GPS recalculating, honestly so was I
3. cat sat on keys, phone, will to live
4. left on time, rehearsed excuse in driveway  <- winner, self-roast
5. traffic was fine, I was the traffic
6. houseplant, coffee, coffee needed a moment
7. dressed, undressed for weather app, redressed worse
8. scenic route through snooze button, nine times
9. mirror disagreement: professional or cry for help
10. sat down for one second, geological time
Writes the excuse to entry.txt.
"""
import os

LINE = (
    "I actually left on time — I just spent twenty minutes in the "
    "driveway rehearsing this excuse, and it still isn't ready."
)
# 118 chars, under the 200-char gate.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
