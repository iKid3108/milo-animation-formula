# Build notes

`main.py` (Python 3.13, stdlib only) writes one UTF-8 text, the
production formula, to `/output/entry.txt`, creating `/output` if missing.
`argv[1]` optionally redirects the output directory for local checks.
The text is written with `write_text(..., encoding="utf-8")` and has no
trailing newline. Length is kept in the 900-1000 character band and is
checked by running `python3 main.py ./out` and measuring `out/entry.txt`.

## Formula design

- `TEMPLATE` carries the `<scene>` slot plus `<light>` and `<camera>`
  slots, so a stranger fills one scene and inherits the locked look.
- `LOCK` gives the cat clause and orders it pasted word for word into
  every scene prompt, so the design cannot drift between shots.
- Chain: ComfyUI, SDXL 1.0 + AnimateDiff-Lightning, 1024x576, 24fps, 4s,
  28 steps, CFG 7, DPM++ 2M/Karras, motion 0.8, context 16/overlap 4,
  Real-ESRGAN 2x, DaVinci Resolve H.264 assembly.
- Seed policy is arithmetic: `41100 + 100 x scene`, so no seed list is
  needed; it is fixed per scene and reused on re-renders.
- Lighting ramps slate-blue rain to an amber lantern key; one slow 35mm
  move per shot, no cuts, so the look holds from street to glow.
- Sound is locked: rain bed -24 LUFS, 220 Hz lantern hum rising 2 dB
  per scene, A-minor cello at 60 BPM, no voice.

## Revisions

1. Draft 1: prose formula, about 1109 characters, over budget.
2. Draft 2: compressed to named fields, about 1050 characters.
3. Draft 3: field-per-line layout at 915 characters.
4. Final: cat clause lifted into a LOCK order, arithmetic seed policy
  added, spacing fixed, length inside 900-1000 characters.
