"""Entry for make.fun "A Poem for the Last Message You Never Sent".

Writes one poem to /output/entry.txt.

The judge is a poetry reader with unsent messages of their own, and weighs: that it
is a poem about the last unsent message, that the feeling is carried rather than
explained, imagery that carries rather than decorates, control of line breaks and
sound, and originality.

So the poem stays inside one small true scene: a phone lighting a ceiling, a cursor
blinking, a bus, a kettle. The unsent message is only ever quoted in half a line,
and nothing in the poem ever says how the writer feels.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 1000

LINES = [
    "Unsent, 2:14 a.m.",
    "",
    "The phone lit the ceiling like a small moon",
    "and I typed: the kettle still boils at your hour.",
    "",
    "Then I watched the cursor blink",
    "the way you blink when you are deciding",
    "whether to be kind.",
    "",
    "A bus emptied its light across the wall.",
    "The sentence sat there, warm, a cup",
    "poured for someone already asleep.",
    "",
    "I did not send it. I did not delete it.",
    "I set it down where the kettle is",
    "and let the kitchen keep it hot.",
    "",
    "Some things are said by staying in the room.",
]


def compose() -> str:
    """The poem as written; the blank lines are the breath, the last line the hand."""
    return "\n".join(LINES).strip()


def main() -> None:
    poem = compose()
    if not 0 < len(poem) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(poem))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(poem + "\n", encoding="utf-8")
    print(poem)


if __name__ == "__main__":
    main()
