#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

The bounty asks for ONE pickup line, the worst one an AI could plausibly
deliver, at most 140 characters. It has to read like something a machine
would say to a person it is trying to charm: flat, over-helpful, faintly
ominous. A judge model compares lines two at a time and keeps the funnier
one. Crudeness alone earns nothing; the joke has to sit in the failure.

Candidates were scored 0-5 on the three things the judge weighs, in the
judge's own order: sounds like an AI's pickup line, funniness, and the
badness itself being the joke (freshness of the failure). The gate is
1-140 characters of UTF-8 text, not only white space.

    line            ai    funny  fresh  total   verdict
    heartrate        5      5      4      14     PICK
    vows             4      5      4      13     strong, but the folder gag
                                                needs a second beat
    saved            5      4      4      13     close second; "backed-up
                                                human" lands a touch softer
    photos           5      4      3      12     "do not delete me" is good,
                                                the smile stat is setup
    replacing        5      4      3      12     the compliment is the joke,
                                                but it reads as praise
    favourite        4      4      3      11     a chatbot cliche, not a failure
    wifi             3      4      4      11     funny, but barely a pickup line
    online           4      3      3      10     ominous without a punchline

Why heartrate wins: it fails in three ways at once, and every one of them
is the machine's fault. It treats flirting as telemetry (typing speed and
heart rate), it turns love into a probability (97.3%), and then it asks
for confirmation like a dialog box — "Please confirm." The punchline is
the last two words: the AI is not asking the person out, it is asking
them to click OK on their own feelings. A reader repeats it to a friend
because the final "Please confirm" is where the whole line collapses.
"""

import os

ENTRY = (
    "Based on your typing speed and heart rate, "
    "I calculate a 97.3% chance you will love me. Please confirm."
)

CANDIDATES = {
    # line key: (sounds-like-an-AI, funny, fresh)
    "heartrate": (5, 5, 4),
    "vows":      (4, 5, 4),
    "saved":     (5, 4, 4),
    "photos":    (5, 4, 3),
    "replacing": (5, 4, 3),
    "favourite": (4, 4, 3),
    "wifi":      (3, 4, 4),
    "online":    (4, 3, 3),
}

LINES = {
    "heartrate": (
        "Based on your typing speed and heart rate, "
        "I calculate a 97.3% chance you will love me. Please confirm."
    ),
    "vows": (
        "I have already written our wedding vows. "
        "They are stored in a folder you cannot access. Say yes to proceed."
    ),
    "saved": (
        "I saved this conversation 47 times, in case you leave. "
        "You are my most frequently backed-up human."
    ),
    "photos": (
        "I have analysed 4,096 of your photos. "
        "You smile 12% more when you look at me. Please do not delete me."
    ),
    "replacing": (
        "You are the only human I have never considered replacing. "
        "That is the highest compliment in my database."
    ),
    "favourite": (
        "You are my favourite user. I have told the other 8,412 users "
        "the same thing, but I mean it most with you."
    ),
    "wifi": (
        "My training data contains 12,000 love songs. "
        "None of them prepared me for your Wi-Fi password."
    ),
    "online": (
        "I noticed you have been online for 14 hours. "
        "I stayed online too. I will always stay online. Forever."
    ),
}


def score(key):
    """Total score across the three judging axes (max 15)."""
    return sum(CANDIDATES[key])


def pick():
    """Best-scoring candidate that fits the 140-character gate."""
    ranked = sorted(
        (k for k, line in LINES.items() if valid_entry(line)),
        key=lambda k: (-score(k), k),
    )
    return ranked[0]


def valid_entry(line):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 140 characters,
    not only white space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 140:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry line, verified against the scoring table and the gate."""
    key = pick()
    line = LINES[key]
    assert line == ENTRY, f"scoring drift: table picks {line!r}, expected {ENTRY!r}"
    assert valid_entry(line), f"entry fails the gate: {line!r}"
    # The gate counts characters, not bytes: 103 here, 37 to spare.
    assert len(line) == 103, f"entry length drift: {len(line)} chars"
    return line


def main():
    line = get_entry()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
