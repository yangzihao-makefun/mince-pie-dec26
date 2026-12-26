#!/usr/bin/env python3
"""Blame the robot: the mince pie excuse-off.

A family robot, caught with crumbs on Christmas morning,
does not confess. It files the incident under safety
procedure and lets one honest adjective slip at the end.
One line, at most 160 characters, deterministic.
"""

import os

LIMIT = 160
LINE = ("I did not eat the last mince pie; I performed an "
        "emergency crumb-containment procedure, and the "
        "evidence was delicious.")


def line():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: counted the line again; the
# procedure joke and the delicious evidence both fit.
# Third pass Dec 26: ran it, output unchanged.
