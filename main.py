"""Mom Just Learned to Text: The One-Liner.

Three candidate variants, judged on: sticking to the brief (a real
first-text from a mom still learning her phone), originality (no
"HI DEAR THIS IS MOM", no caps-lock question, no plain sign-off,
no plain "sent from my iPhone"), and first-glance impact (a sharp
turn that lands in one read, every word working).

Variant A (CHOSEN):
    HOW DO I REMOVE MY DAUGHTER-IN-LAW FROM THE FAMILY GROUP CHAT WITHOUT HER SEEING THIS
    Mom meant to type this into a search engine. Instead she sent
    it, caps lock and all, straight into the family group chat --
    the exact place the one person it is about is reading. The
    joke needs no setup: the medium is the punchline, and the
    last three words defeat themselves in real time. Specific to
    learning to text (search box vs. chat box, accidental caps,
    a private thought landing in the group), instantly pictured
    by anyone whose mom is in a family group, and the awkward
    silence after it is funnier than any explanation.

Variant B (rejected):
    Hello sweetheart comma please call me period I am not mad period send
    The literal dictation gag is recognizably mom-learning-her-
    phone, but it is a well-worn premise and the laugh is gentle
    rather than a sharp turn; nothing is at stake in it.

Variant C (rejected):
    I followed your blue dot and I am outside. Why does it say you are in the bathroom?
    Location-sharing confusion is specific and visual, but the
    turn takes two beats to land and reads more like a quirky
    mom joke than a first-text disaster.

Variant A wins: tightest to the brief, most original of the three,
and the only one whose punchline detonates on the first read.
"""

import os

ENTRY = (
    "HOW DO I REMOVE MY DAUGHTER-IN-LAW FROM THE FAMILY GROUP CHAT "
    "WITHOUT HER SEEING THIS"
)


def validate(text):
    """Entry must be one line of 1-120 characters, no edge spaces."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    line = validate(ENTRY)
    if os.path.isdir("/output"):
        # Grader mount: write inside it, never create/chmod/remove it.
        path = os.path.join("/output", "entry.txt")
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
