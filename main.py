#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line from a pillow with a grudge.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The judge compares pillow excuses
on, in order: a funny line spoken by a pillow defending itself for
making its owner late; an unexpected punchline that turns the delay
into a twist; a voice distinctly the pillow's own, with its own
grudges, logic and nerve; immediate clarity in a single reading;
and one crisp line within 160 characters, no padding, no second
weaker joke. Wordplay for its own sake does not count.

Reasoning behind the chosen line:
- It opens with a confession that is really a boast: "I held your
  head hostage this morning". Only a pillow can say that literally
  -- it spends the night under the owner's head -- so the voice is
  the pillow's from the first clause, and the lateness is explained
  by the crime itself: the owner was detained, not merely sleepy.
- The motive is a pillow-specific grudge, not a generic excuse:
  "eight years of drool". Drool is the one insult only a pillow
  endures nightly, and the specific span of years makes the resentment
  feel long-nursed rather than invented this morning.
- The ransom is absurdly small -- "one apology" -- which flips the
  power balance: the pillow asked for almost nothing, so the blame
  lands back on the owner. A pillow defending itself should sound
  aggrieved, not sorry, and this one is negotiating from strength.
- The punchline, "You slept through the negotiations.", is the twist
  the setup hides: there was a whole hostage negotiation, with terms
  and a deadline, and the owner missed it by doing the very thing
  that made them late. It ends the line, so nothing sags after it,
  and it needs no second joke to land.
- At 121 characters it sits well inside the 160 gate with no padding:
  crime, motive, ransom, punchline, each clause earning its place.

Drafts considered and rejected:
- "Your alarm rang, you hit snooze, then blamed me -- I am literally
  the only one here who cannot get up." Clean logic, but it is a
  remark about the owner, not a pillow with a grudge, and the turn
  is visible from the first clause.
- "I let you oversleep because last night you called me 'just foam'
  -- enjoy explaining to your boss that foam has feelings." The
  wounded-pride angle is good, but "foam has feelings" explains the
  joke instead of landing it.
- "Don't blame me: you set three alarms, snoozed all three, and used
  me as the witness protection program." Vivid, but the pillow is a
  bystander in its own alibi; the brief wants it defending itself.
- "Your head was heavy, your alarm was loud, and I chose peace: tell
  your boss the pillow unionized." "Unionized" is a strong last word,
  yet nothing before it builds a grievance the union would strike over.
- "I detained you for crimes against bedding: drooling, snoring, and
  flipping me to the cold side at 3 a.m." Good pillow texture, but it
  ends on a list, and a list leaks the laugh out of the tail.
- "You owe me eight years of drool, so tonight I collected: twenty
  extra minutes, with interest, while your alarm begged." Debt
  collection is close, but "with interest" is wordplay doing the work
  the hostage negotiation does with a scene.
- Any "five more minutes" or snooze-button line. That is the first
  excuse every entrant reaches for; the brief rewards the twist the
  reader did not see coming.

Chosen text: 121 characters, 21 words, one line, a pillow's crime,
grudge and ransom in the setup and a single punchline at the end.
"""

import os
from pathlib import Path

ENTRY = (
    "I held your head hostage this morning — ransom: one apology "
    "for eight years of drool. You slept through the negotiations."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Enforce the gate plus exactly one clean line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end on its punchline punctuation")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
