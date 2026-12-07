"""make.fun entry: Best AI Video Formula for Animation.

Writes a compact, repeatable AI animation video formula (prompt
template, workflow, tool chain, settings, character/sound/quality
locks, applied scene by scene to the Milo story) to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

ENTRY = (
    "THE 3-LOCK FORMULA\n"
    'Template: "[CHAR] + [ACTION] + [SETTING], [STYLE], [LIGHT], '
    '[CAMERA], [MOTION] \u2014 seed 4242, ref milo.png."\n'
    'CHAR SHEET (repeat verbatim): "Milo, small orange tabby cat, big '
    'green eyes, blue knitted scarf."\n'
    "WORKFLOW: 1) Freeze sheet, seed 4242, ref image (Midjourney "
    "--cref). 2) Write scene prompts from template. 3) Image-to-video "
    'in Kling 2.1. 4) Voice: one ElevenLabs voice "Milo-warm" for '
    "every meow and line. 5) Mix: rain loop -18 dB, piano 60 bpm, "
    'meow on the beat. 6) Edit in CapCut: 9:16, 24 fps, LUT "Warm '
    "Gold\" on all scenes. 7) Last frame of scene N = first frame of "
    "N+1.\n"
    "SCENES \u2014 Milo and the Rain Lantern: 1) Milo walks alone in "
    "gentle rain, lantern unlit, slow push-in. 2) Lantern glows warm "
    "gold, rain turns to sparkles, slow orbit. 3) Milo shares the "
    "light with friends under one big umbrella, wide static shot.\n"
    "QUALITY LOCK: 9:16, 24 fps, Pixar-style 3D, soft warm light, "
    "motion 5/10, no camera shake.\n"
    "CHECK: re-roll drifted shots with same seed and ref."
)


# Gate for this mini: /output/entry.txt must be 1-1000 UTF-8 characters,
# not only white space.
MAX_CHARS = 1000


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError("entry does not fit the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("entry file does not match the entry text")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
