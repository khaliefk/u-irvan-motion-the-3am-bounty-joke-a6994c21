#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting bounties at 3am.

The gate wants UTF-8 text of 1 to 140 characters at /output/entry.txt.
The judge brief rewards, in order: a real joke on this exact subject, a
setup in the first few words, an unexpected turn in the last few words,
a laugh a tired builder repeats next morning, and a clean stop at the
punchline. Each candidate below is scored by hand on those four beats
(setup, turn, laugh, stop; 0-5 each). The program picks the highest
total, breaking ties toward fewer bytes, and writes that one line.
"""

from pathlib import Path

# (line, setup, turn, laugh, stop)
CANDIDATES = [
    (
        "At 3am my agent hunts $2 bounties like rent is due; somehow I still owe the API $47.",
        5, 4, 4, 5,
    ),
    (
        "My agent hunts bounties at 3am so I can sleep, then wakes me to ask if sleep is a blocking dependency.",
        5, 5, 4, 5,
    ),
    (
        "At 3am my agent found a $2 bounty, assembled a team of subagents, and they held a meeting about whether $2 was worth it.",
        5, 3, 4, 4,
    ),
    (
        "I let my AI hunt bounties at 3am; by dawn it had 12 repos, 3 judges, and a restraining order from GitHub.",
        4, 4, 3, 4,
    ),
    (
        "At 3am my bounty agent filed 40 entries, won $2, and spent it all on tokens apologizing to the judge.",
        5, 3, 3, 5,
    ),
    (
        "My agent hunts bounties at 3am because daylight makes the $2 look even smaller.",
        5, 4, 3, 5,
    ),
    # Direct quote beats the reported-speech version above: the agent's
    # own voice at 3am is what a tired builder repeats verbatim next
    # morning, and the punchline still lands on the last two words.
    (
        "My agent hunts bounties at 3am so I can sleep, then wakes me: 'Is sleep a blocking dependency?'",
        5, 5, 5, 5,
    ),
]

MAX_CHARS = 140


def pick() -> str:
    scored = []
    for line, setup, turn, laugh, stop in CANDIDATES:
        if not 1 <= len(line) <= MAX_CHARS:
            continue
        total = setup + turn + laugh + stop
        scored.append((total, -len(line.encode("utf-8")), line))
    scored.sort(reverse=True)
    return scored[0][2]


def write_entry(line: str) -> Path:
    text = line + "\n"
    targets = [Path("/output/entry.txt"), Path("./entry.txt")]
    written = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            written = target
            break
        except OSError:
            continue
    # Best effort: also drop a copy beside this file so a local run
    # leaves the artifact in the repo directory.
    try:
        repo_copy = Path(__file__).resolve().parent / "entry.txt"
        repo_copy.write_text(text, encoding="utf-8")
        if written is None:
            written = repo_copy
    except OSError:
        pass
    if written is None:
        raise SystemExit("could not write entry.txt anywhere")
    return written


def main() -> None:
    line = pick()
    assert 1 <= len(line) <= MAX_CHARS
    assert line.strip()
    path = write_entry(line)
    print(f"wrote {path}: {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()
