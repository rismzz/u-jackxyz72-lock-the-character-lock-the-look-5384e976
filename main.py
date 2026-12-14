#!/usr/bin/env python3
"""Lock the Character, Lock the Look — reusable AI video formula.

Dense, numbered, checkable: reference sheet + identity anchors,
shot template with negative prompt, continuity (seed/references/
LoRA/wardrobe/transitions), constant sound, QC/export, and a
troubleshooting checklist — all inside 1,000 characters.
"""

import os
from pathlib import Path

PARTS = [
    "1 REF: sheet front/3-4/side/back + 6 expressions; paste anchors "
    "verbatim every prompt: face/eyes, hair, outfit, palette hex, "
    "proportions (head:body), signature prop.",
    "2 SHOT: '[ANCHORS], [ACTION/EXPRESSION], [SETTING], medium shot, "
    "eye-level, 35mm, soft key light left, [STYLE], clean outlines' "
    "negative: 'different face/outfit, extra fingers, morphing, text'.",
    "3 CONTINUITY: same seed + face/wardrobe refs every shot; "
    "LoRA/adapter if supported (15-30 refs); wardrobe/prop/background "
    "never change; cut on action, match eyeline/direction, last "
    "frame = next first frame.",
    "4 SOUND: one voice profile (age/pitch/accent/pace) or clone; "
    "dialogue <=2.5 words/sec, 0.3s pauses; voice first, lip-sync to "
    "it; constant ambience, music -18dB under dialogue, SFX on beats.",
    "5 QC: reject face drift/flicker; inpaint hands/eyes; upscale 2x "
    "after edit, interpolate 24fps, export H.264 1080p, -14 LUFS. "
    "FIX: drift=raise ref weight, lower motion; flicker=same seed + "
    "denoise; lip-sync off=re-time dialogue.",
]

ENTRY = " ".join(PARTS)
MAX_CHARS = 1000  # brief + sealed gate: entry.txt is 1-1000 characters


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars (max {MAX_CHARS})"
    for key in ("REF:", "SHOT:", "CONTINUITY:", "SOUND:", "QC:", "FIX:",
                "seed", "LoRA", "lip-sync", "upscale", "negative"):
        assert key in ENTRY, f"formula missing {key}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
