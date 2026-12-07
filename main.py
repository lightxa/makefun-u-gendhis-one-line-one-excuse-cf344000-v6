"""One Line, One Excuse - variant 6.

Writes a single funny sentence giving an excuse for a game studio
that delayed its biggest game yet again, to /output/entry.txt.

The excuse: the speedrunners hired to test the game finished it in
nine minutes, so the studio is rebuilding the entire game out of
spite. One concrete incident, one mechanism, one escalation, landing
in a single breath, in the voice of a studio statement quietly
falling apart. It uses none of the earlier variants' angles: no
union, no unbeatable boss, no NPCs, no lost save file or memory
card, no impossible calendar date.

Pure standard library, deterministic, no network at runtime.
"""

ENTRY = (
    "We delayed our biggest game again because the speedrunners we "
    "hired to test it finished it in nine minutes, and we are now "
    "rebuilding the entire game out of spite."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the entry against the kit gate: 1 to 200 chars, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
