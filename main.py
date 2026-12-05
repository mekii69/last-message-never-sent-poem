#!/usr/bin/env python3
"""Write one poem about the last message never sent.

No network, no randomness, no clock: the same poem, byte for byte,
on every run. The output path is the grader's output directory
(MAKEFUN_OUTPUT_DIR), an explicit argument, or /output/entry.txt.
"""

import os
import sys

POEM = """At 2:14 a.m. I typed it all:
how I missed you, how the house
still keeps your side of the bed
cold, how I say your name
in empty rooms, like a prayer
I no longer know how to believe.

I wrote about the rain that night,
the way you laughed with your whole
face. I wrote how sorry stayed
too long in my throat and turned
to pride, and pride to silence.

Then I read it back and heard
how much I needed you to answer.
So I deleted every word but one.

It is still there, unsent --
a small light left burning
for a courage I have not found.

Forgive me. I meant to say it plainly:
I love you. I still do.
"""


def output_path(argv):
    if len(argv) > 1:
        target = argv[1]
        if os.path.isdir(target):
            return os.path.join(target, "entry.txt")
        return target
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv):
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
