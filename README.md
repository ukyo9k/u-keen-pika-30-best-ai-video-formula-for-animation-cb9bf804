# Best AI Video Formula for Animation — Lock Character, Sound & Quality

![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)
![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ukyo9k/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ukyo9k/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula for AI animation video that locks one character, one sound and one look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern".

## How it works

Run `python3 main.py` and it writes the formula text to `/output/entry.txt` (980 characters, deterministic, Python 3 stdlib only).

The formula covers:

- **Character lock** — a fixed character sheet (Milo: small orange tabby cat, big green eyes, blue knitted scarf), fixed seed 4242, and the reference image `milo.png` pasted into every scene prompt.
- **Sound lock** — one ElevenLabs voice ("WarmCat") for Milo's meow in every scene, a rain loop at −18 dB, and gentle piano at 60 bpm.
- **Quality lock** — 9:16, 24 fps, Pixar-style 3D, soft warm lighting, denoise on, upscale to 1080p.
- **Workflow** — lock sheet + seed + ref, generate stills (Midjourney / Kling img2vid), animate 4 s clips at motion strength 5, edit in CapCut with one shared LUT, check each frame against the reference and regenerate on drift.
- **Carry-over** — reuse seed 4242 and `milo.png`, and use the last frame of each scene as the first frame of the next, so Milo, the sound and the look survive from scene to scene.
