# Lock the Character, Lock the Look

One dense, reusable AI video formula that keeps an animated character recognizable in every shot, with a steady voice, clean sound and a polished finish — written for a make.fun bounty.

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/viseweb3/lock-character-makefun-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/viseweb3/lock-character-makefun-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

## Entry

> 1 LOCK: Make a reference sheet (front/side/back/6 expressions) for original [NAME: face, hair, outfit, palette hex, proportions]; never redesign — paste the same identity block into every prompt. 2 SHOT TEMPLATE: '[identity block], [action/emotion], [set/props], [camera: lens/move], [lighting], [style], negative: morphing, extra fingers, outfit/color change, text.' 3 CONTINUITY: same seed, reference image/LoRA/adapter, wardrobe, prop side and background layout; end frame = next start frame; cut on action. 4 SOUND: one voice profile [age/tone/accent/pace]; record all lines first, max 12 words/shot, lip-sync to clean dialogue, then ambience/music/SFX under voice (-18dB). 5 FINISH: denoise/deflicker, fix hand/face drift, upscale 2x, interpolate to 24fps, export 1080p H.264. FIX: drift -> raise reference weight, lower motion; flicker -> same seed + deflicker; bad sync -> shorten line, re-time.

## Run

```bash
python3 main.py
```

Writes the entry text exactly, with no trailing newline, to `/output/entry.txt`. The script also asserts the 1,000-character bounty limit before writing.
