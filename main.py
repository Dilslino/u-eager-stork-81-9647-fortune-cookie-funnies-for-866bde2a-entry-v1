"""Fortune cookie entry: writes one single-line fortune to /output/entry.txt.

Deterministic, no network, no environment input. The fortune is a fixed
string: a real fortune-cookie message aimed at a software engineer, with
a joke that lands on a first read, under the 120-character gate.
"""

import os

FORTUNE = "You will meet a tall, dark stranger: a segfault, living in your code since Tuesday, and he knows where you sleep."
MAX_CHARS = 120

# The entry is exactly this one line: no trailing newline, no extra text,
# so the gated file is byte-identical on every run.
assert "\n" not in FORTUNE and "\r" not in FORTUNE


def main():
    text = FORTUNE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("fortune must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
