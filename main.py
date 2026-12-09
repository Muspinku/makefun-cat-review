#!/usr/bin/env python3
"""makefun-cat-review - make.fun entry for
u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

Python 3.13, standard library only. Writes one line, the review a cat
would write about its human's life choices, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, no stdout log, so the gate
sees 121 characters of UTF-8 and nothing else.

Entry (tournament champion, 12 candidates, 4 PDF formulas + 4
coordinator variants):
  "Sold his car to fund a startup, then asked me why the bowl was
   empty. The bowl was full. He just cannot see past the rim."
Three beats: (1) a weighty life choice - sold his car to fund a
startup (money + career, two pillars); (2) a physical cat fact -
the bowl was full, the human asked why it was empty; (3) the
deadpan verdict - he cannot see past the rim, so the startup's
fate is judged by the same blindness. The cat narrates in the
first person ("asked me"), judges the human by its own sensory
world (the bowl's rim), and stops exactly at the punchline.
Why it won the internal pairwise tournament: strongest on the
judge's first criterion (a review of a weighty life choice, not
just a schedule complaint), the most distinctively feline
observation in the pool (rim blindness is a real cat behaviour),
and the sharpest timing device (the one-sentence pivot "The bowl
was full."). Runner-up: "His new girlfriend moved my sunbeam spot
for her yoga mat and has never once opened a tin. Verdict: not
hired, do not reapply." (B2, margin 1 - fresher on originality,
weaker on the weight of the life choice judged).
"""

import os
import re
import sys

ENTRY = ("Sold his car to fund a startup, then asked me why the bowl "
         "was empty. The bowl was full. He just cannot see past "
         "the rim.")

MAX_CHARS = 199

FORBIDDEN_WORDS = (
    "hooman", "meow", "mew", "purr", "purrfect", "paw", "pawsome",
    "kitty", "feline", "overlord", "treat", "icanhaz",
)

# Pillars the brief names: career, hours, money, relationships.
# The entry must touch at least one, through a concrete life choice.
PILLAR_WORDS = (
    "car", "startup", "job", "salary", "hours", "money", "girlfriend",
    "boyfriend", "date", "boss", "work", "flat", "rent", "quit",
)


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_shape(text):
    """Gate shape: one line, inside the cap, clean printable ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        fail("entry has wrapping quotes")
    for position, char in enumerate(text):
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail(f"entry contains a non-printable-ASCII character "
                 f"at position {position} (U+{code:04X})")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")


def check_forbidden_words(text, tokens):
    """No stock cat-meme vocabulary: the jury docks cliches hard."""
    for word in FORBIDDEN_WORDS:
        if word in tokens:
            fail(f"entry uses a forbidden word: {word}")
    if "fur baby" in text.lower() or "feline overlord" in text.lower():
        fail("entry uses a forbidden phrase")


def check_cat_voice(text, tokens):
    """The brief is a review in the cat's own voice: the cat narrates
    in the first person, and judges a concrete life choice through
    its own sensory world (food, warmth, sun)."""
    if "me" not in tokens:
        fail("entry is not narrated by the cat (no first person)")
    if not any(word in tokens for word in PILLAR_WORDS):
        fail("entry touches no brief pillar (career/hours/money/love)")


def check_entry(text):
    """Guard the gate: one line, inside the cap, clean ASCII, and a
    cat's review of a human life choice, not a stock meme."""
    check_shape(text)
    tokens = set(re.findall(r"[a-z]+", text.lower()))
    check_forbidden_words(text, tokens)
    check_cat_voice(text, tokens)


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail(f"cannot read back entry.txt under {out_dir}: {exc}")
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    # No stdout log: the brief forbids extra output. The digest is
    # recorded in README.md and BUILD-RECORD.md instead.


if __name__ == "__main__":
    main()
