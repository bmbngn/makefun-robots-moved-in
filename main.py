"""Entry for the make.fun bounty 'The Robots Moved In: One-Line Joke Contest'.

Writes one deterministic line to /output/entry.txt (gate: 1-240 chars).
The takeover is not lasers; it is three appliances doing their own jobs
while the human is demoted to houseplant.
"""

import os

ENTRY = (
    "The car drives itself, the fridge shops itself, the vacuum cleans "
    "itself \u2014 I just live here now, like a houseplant with a password."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): three parallel takeovers, then
# the human demoted to houseplant-with-password. One sentence; kept.
