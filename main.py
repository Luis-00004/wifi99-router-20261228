#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent — one-line router excuse entry.

Mechanism: years of neglect (undusted, paperclip-reset, pun name) build
a grievance ledger; at 99% the router treats the last 1% as a pension
it has earned and retires mid-download instead of finishing the job.
The punchline lands last, so the drop is explained by the retirement.

Writes the final line to /output/entry.txt.
"""
import os

LINE = "Six years undusted, paperclip-reset, and named a pun — at 99% I kept the last 1% as my pension and retired mid-download."


def main():
    if not (1 <= len(LINE) <= 180):
        raise ValueError("line must be 1-180 characters")
    if not LINE.strip():
        raise ValueError("line must not be whitespace only")
    LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
