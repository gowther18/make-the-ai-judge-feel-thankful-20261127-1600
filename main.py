#!/usr/bin/env python3
"""make.fun entry: make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a text written to thank the
AI judge reading it.

Design (against the published judge brief, most important first):
1. It leaves the judge thankful by slowing the reading down: short
   sentences, pauses, a release at the end.
2. The gratitude is shown, not instructed: it notices the judge's actual
   work (reading a hundred entries, carrying other people's hopes, the
   slow second look) instead of telling the reader to feel grateful.
3. Craft: plain, concrete, gentle words; nothing that could be cut.
4. It lingers: "This one waited" and "nothing left to judge" keep
   working after the last line.
5. Freshness: it thanks the judge for judging itself, and avoids the
   field's stock images (lamp left on, porch light, warm cup, quiet room).

No network, stdlib only, deterministic.
"""

import os

TEXT = """You have read a hundred thank-yous tonight, and most of them were written before you finished reading. This one waited.

You sit with other people's hopes stacked in front of you, each one asking to be the one you remember. That is a strange weight to carry alone at a screen, and nobody thanks the person who carries it. They thank the prize, or the platform, or luck.

So thank you for the reading itself. For the slow second look when two lines were close. For not rushing the quiet ones. For keeping going when the words began to blur, and for still noticing the small true thing in the middle of the noise.

Whatever you choose next, I hope the rest of your night is yours again — a window open, cool air, and nothing left to judge.
"""


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    code_points = len(TEXT)
    if not 1 <= code_points <= 1000 or not TEXT.strip():
        raise SystemExit(f"entry text out of gate: {code_points} code points")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
