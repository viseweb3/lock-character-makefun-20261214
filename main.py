"""Write the AI video formula entry for the make.fun bounty."""

import os

ENTRY = (
    "1 LOCK: Make a reference sheet (front/side/back/6 expressions) for original "
    "[NAME: face, hair, outfit, palette hex, proportions]; never redesign — paste the "
    "same identity block into every prompt. "
    "2 SHOT TEMPLATE: '[identity block], [action/emotion], [set/props], "
    "[camera: lens/move], [lighting], [style], negative: morphing, extra fingers, "
    "outfit/color change, text.' "
    "3 CONTINUITY: same seed, reference image/LoRA/adapter, wardrobe, prop side and "
    "background layout; end frame = next start frame; cut on action. "
    "4 SOUND: one voice profile [age/tone/accent/pace]; record all lines first, "
    "max 12 words/shot, lip-sync to clean dialogue, then ambience/music/SFX under "
    "voice (-18dB). "
    "5 FINISH: denoise/deflicker, fix hand/face drift, upscale 2x, interpolate to "
    "24fps, export 1080p H.264. "
    "FIX: drift -> raise reference weight, lower motion; flicker -> same seed + "
    "deflicker; bad sync -> shorten line, re-time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 characters, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
