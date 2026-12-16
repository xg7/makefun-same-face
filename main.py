#!/usr/bin/env python3
"""Entry for make.fun bounty: One Formula, Same Face: A Reusable AI Image Recipe.

Repo: xg7/makefun-same-face
One reusable image formula: a face, style and light that hold across a set
of images, an example character in three scenes, a prompt template and a
quality checklist.
"""

from pathlib import Path

ENTRY = (
    "FACE LOCK: [NAME], [AGE], [GENDER], [HAIR], [EYES], [SKIN], [STYLE]. "
    "LIGHT: soft [KEY LIGHT] at 45 degrees, gentle [FILL].\n"
    "TEMPLATE: \"Portrait of [FACE LOCK], [SCENE], [LIGHT], [STYLE], "
    "photorealistic, 85mm.\"\n"
    "EXAMPLE — Mira, 26, woman, long black hair, brown eyes, fair skin, "
    "cinematic. 1) Mira at a Bandung cafe, morning light. "
    "2) Mira on Braga street at dusk, neon glow. "
    "3) Mira by the pool at noon, harsh sun.\n"
    "CHECK: same hair, eyes and skin in every scene; same style words; "
    "no face drift."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
# Keep it short enough to read at a glance: formula, template, example, check.
# Mira is the example; any [FACE LOCK] fills the same slots.
# The template stays identical; only [SCENE] and [LIGHT] change.
assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
