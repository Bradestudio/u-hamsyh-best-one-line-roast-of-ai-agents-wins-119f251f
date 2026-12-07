"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes one single-sentence roast of overhyped AI agents to entry.txt.

Why it lands: the agent brags the job is finished, but the only thing
it actually produced is a plan to rename it — confidence, zero delivery.

Python standard library only: no network, no clock, no local imports.
The output directory comes from MAKEFUN_OUTPUT_DIR and falls back to
/output. The line is written with no trailing newline, then read back
and checked byte for byte so the file on disk is exactly the line below.
"""

import os

ROAST = "It proudly announced the task was done, then I opened the file and found a 40-page plan for renaming it."


def check(line):
    """Enforce the gate: 1-160 characters, one line, not blank."""
    if not line or not line.strip():
        raise SystemExit("roast must not be empty or whitespace-only")
    if len(line) > 160:
        raise SystemExit("roast is %d characters, over the 160 limit" % len(line))
    if line != line.strip():
        raise SystemExit("roast must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("roast must be a single line")
    if "\t" in line:
        raise SystemExit("roast must not contain tab characters")
    return line


def main():
    line = check(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise SystemExit("entry.txt does not match the roast")


if __name__ == "__main__":
    main()
