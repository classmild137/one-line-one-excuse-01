"""One Line, One Excuse entry for make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

The program writes a single funny sentence — an excuse for a game studio
that delayed its biggest game yet again — to /output/entry.txt. The joke
turns the oldest bug in games inside out: the final boss fell through the
floor, unionized over it, and now HR is holding up the launch. The output
is fully deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "The game is delayed because the final boss fell through the floor, "
    "unionized, and HR won't let us ship until his complaint is resolved."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 200 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 200, "entry line outside 1-200 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
