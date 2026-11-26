"""Entry for make.fun's "The Funniest Honest Appliance Error" bounty.

Writes the one-line error message to entry.txt in the output directory.
The appliance: a kettle that has given up boiling water for a forgetful human.
"""

import os

LINE = "ERROR: I boiled the water twice. You walked away twice. It is cold again, and I am not boiling it a third time."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
