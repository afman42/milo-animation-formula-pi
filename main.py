import os
from pathlib import Path


ENTRY_TEXT = """MILO LOCK: paste verbatim; swap [SCENE].
LOCK='Milo: round orange tabby, cream muzzle/chest/paws, 3 forehead stripes, nicked left ear, amber eyes, teal collar+bell; 2D gouache, teal rainy night, amber glow, wet-cobble reflections; no text/animals/drift.'
PROMPT=[LOCK]+[shot/lens]+[action]+[emotion]+'prev last frame=first; match pose/light/rain.'
SOUND: rain -14dB, 1 thunder, no voice (same purr/meow), hum 220Hz+glass tick, piano C-E-G, -16 LUFS.
FLOW: 1 Midjourney v6.1 --ar 16:9 --style raw --s 250 --seed 7701, ref --cref --cw 100. 2 Upscale. 3 Runway/Kling img2vid 5s 24fps motion3/10 locked/slow-dolly seed7701. 4 Reject+regen on stripe/ear/collar/palette drift. 5 DaVinci Rec.709 teal/amber LUT70% grain12%, cut on bell/hum.
SCENES: 1 WS rainy street, shakes rain, awning. 2 MS follows hum, splashes puddles. 3 CU cracked lantern in gutter. 4 Nudge: bell rings, light blooms on face. 5 WS glows, rain eases, curls beside it, piano resolves.
QA: same cat/rain/hum/palette/lens? No=redo shot."""


def write_entry(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
