#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line -- final polish (round 3).

Competition: u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15
($2, free, 3 blind rounds). Round 1 ranked 2841 of 2889; round 2's
deadpan security disaster (one trusting if statement, an admin panel
renamed 'the honour system', 312 tests that only test that if) climbed
to 689 of 3919 at about 52.8%. The final keeps that winning shape --
a calm catastrophe, a euphemistic rename, and the safety system now
validating the disaster -- but moves it to fresh ground: backups.

CANDIDATES (all original, drafted in-session for this final):

A. "Moved all refunds into the tip jar, renamed chargebacks 'customer
   compliments', and our 418 fraud alerts now applaud every transaction
   twice before approving it." (24 words)
   REJECTED: the rename is good, but applauding fraud alerts are a
   vaguer image than the other two closers, and 'twice' is a number
   doing no comic work.

B. "Deleted all 14 backups to free up space, renamed the recycle bin
   'the archive', and our 96 restore drills now rehearse rebuilding
   production from a screenshot." (26 words)
   CHOSEN: three escalating beats, each concrete (14 backups, the
   archive, 96 drills), cheerful and certain about something genuinely
   alarming, and the last word is the twist -- the drills that exist to
   prove recovery works now rehearse it from a screenshot, so the
   safety ritual survives while the safety does not.

C. "Replaced every error alert with a motivational poster, renamed
   downtime 'quiet hours', and all 203 health checks now confirm the
   poster is still hanging straight." (26 words)
   REJECTED: the poster hanging straight is a lovely visual, but the
   stakes are lower than B (silenced alerts versus deleted backups)
   and 'quiet hours' is a softer rename than 'the archive'.

Deterministic, standard library only. The program checks the chosen
line against the brief (one sentence, 22-28 words, no tired developer
cliche, clean whitespace), prints it, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set (otherwise
entry.txt beside this file), and reads the file back to verify it
byte for byte. Repeated runs produce identical output.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Deleted all 14 backups to free up space, renamed the recycle bin "
    "'the archive', and our 96 restore drills now rehearse rebuilding "
    "production from a screenshot."
)

WORD_RANGE = (22, 28)

CLICHES = (
    "works on my machine",
    "turn it off and on",
    "quick fix",
    "temporary",
    "todo",
    "fixme",
    "lgtm",
)


def problems(line):
    """List every way the line breaks the brief; empty means it fits."""
    found = []
    if line != line.strip():
        found.append("leading or trailing whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t", "  ")):
        found.append("not one cleanly spaced line")
    if not line.endswith(".") or line.count(".") != 1:
        found.append("not exactly one sentence")
    words = len(line.split())
    if not WORD_RANGE[0] <= words <= WORD_RANGE[1]:
        found.append("%d words, want %d-%d" % (words, *WORD_RANGE))
    for cliche in CLICHES:
        if cliche in line.lower():
            found.append("tired cliche: %s" % cliche)
    numbers = [token for token in line.split() if any(ch.isdigit() for ch in token)]
    if len(numbers) < 2:
        found.append("fewer than two concrete numbers")
    return found


def destination():
    """The grader's output directory if named, else beside this file."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def run():
    faults = problems(ENTRY)
    if faults:
        for fault in faults:
            print("brief violation: %s" % fault, file=sys.stderr)
        return 1
    payload = (ENTRY + "\n").encode("utf-8")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("read-back mismatch: %s" % target, file=sys.stderr)
        return 1
    print(ENTRY)
    print("[%d words, %d chars -> %s]" % (len(ENTRY.split()), len(ENTRY), target))
    return 0


if __name__ == "__main__":
    sys.exit(run())
