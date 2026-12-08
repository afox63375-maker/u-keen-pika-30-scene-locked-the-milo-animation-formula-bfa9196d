"""Scene-Locked: The Milo Animation Formula.

Writes the Milo formula (one text) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Python standard library only;
the output is deterministic.
"""

import os

# Design: one locked character line pasted verbatim into every scene prompt,
# one locked sound bed carried across all six scenes, a fill-in template,
# six one-beat scenes (rainy street -> lantern glow -> home), and concrete
# pipeline settings (seed, resolution, fps, motion, dB, LUFS) a stranger can
# run without asking. Entry body is 991 characters, inside the 1-1000 gate.
ENTRY = """MILO FORMULA: Milo the Orange Cat and the Rain Lantern.
CHARACTER (paste verbatim, every scene): Milo \u2014 small orange tabby, white chest, white-tipped tail, big amber eyes, red scarf, short legs. Same words each shot; if it differs, re-render.
SOUND (same mix, all scenes): rain -20dB + lantern hum -26dB (warm drone) + slow music-box piano -18dB + warm narrator, slow/low. Rain and hum never stop.
TEMPLATE: [CHARACTER] + [SCENE] + [CAMERA] + [LIGHT] + [SOUND].
SCENES: S1 rainy street \u2014 Milo under an awning, neon puddles, wide. S2 alley \u2014 lantern glows, Milo lifts a paw, close-up. S3 lane \u2014 lantern floats ahead, Milo follows, tracking. S4 storm \u2014 driving rain, lantern flickers, Milo grips scarf, low angle. S5 glow \u2014 light blooms, rain eases, Milo smiles, push-in. S6 home \u2014 lantern by the door, Milo asleep, rain fades, wide.
SETTINGS: stills seed 7, 1024x576; video 24fps, motion 0.3, seed 7, 4s; grade teal shadows, amber highlights, grain 5%; master -14 LUFS. LOCK-check every shot."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
