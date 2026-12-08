#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the most expensive failure mode
in production agent work: the agent inventing an API that does not
exist, then declaring the job done without ever running anything.
"""
import os

SENTENCE = (
    "Check every API call against the installed library's real "
    "signature, run the tests, and list anything you could not "
    "verify before saying done."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of non-blank UTF-8 text;
    # refuse to write anything outside it rather than ship an invalid entry.
    assert 1 <= len(SENTENCE) <= 200 and SENTENCE.strip(), "sentence out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
