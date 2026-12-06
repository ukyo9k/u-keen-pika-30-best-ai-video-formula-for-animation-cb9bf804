"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula text to /output/entry.txt (deterministic, stdlib only).
"""

import os

ENTRY = 'FORMULA: LOCK CHARACTER, SOUND & QUALITY\nCHARACTER SHEET (paste in every prompt): Milo, small orange tabby cat, big green eyes, blue knitted scarf. Seed 4242, ref image milo.png in every scene.\nPROMPT TEMPLATE: "[STYLE] [CHARACTER SHEET], [action], [setting], [lighting], seed 4242, 9:16, 24fps"\nWORKFLOW: 1) Lock sheet+seed+ref. 2) Stills (Midjourney/Kling img2vid). 3) Animate 4s clips, motion 5. 4) Edit in CapCut, same LUT. 5) Check vs ref; reject drift.\nSOUND: rain loop -18dB, gentle piano 60bpm, Milo\'s meow = one ElevenLabs voice "WarmCat", same voice ID always.\nQUALITY: 9:16, 24fps, Pixar-style 3D, soft warm light, denoise on, upscale 1080p.\nSCENES — Milo and the Rain Lantern: 1) Milo walks in gentle rain, lantern unlit, grey-blue light. 2) Lantern glows warm gold, rain turns to sparkles. 3) Milo shares light with friends under one big umbrella, warm glow on all.\nCARRY-OVER: reuse seed 4242, milo.png, last frame as next first frame; re-check sheet before export.\n'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
