"""Form 1-B Was in the Last Percent: a router's one-line excuse.

Writes one line to /output/entry.txt for make.fun's "Wi-Fi Drops
at 99 Percent: The Router's Funniest One-Line Excuse" bounty. The
router hides behind procedure: finishing the download needs a
form, and the form was inside the part that never arrived. It is
a fixed string written for this bounty: no network, no clock, no
randomness, no input, so every run is byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir> for a local check.
"""

import os
import sys

# Three beats in 74 characters: the bureaucratic cap at 99%, the
# named form that would lift it, and the loop closing -- the form
# itself never arrived. Punch phrase "last 1%" stays last.
LINE = (
    "Per policy, 99% is the maximum without Form 1-B, "
    "which was in the last 1%."
)
LIMIT = 180  # one single line of at most 180 characters


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        print("error: line must be one non-empty line within the limit",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
