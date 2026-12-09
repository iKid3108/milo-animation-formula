# Build notes

`main.py` (Python 3.13, stdlib only) writes one UTF-8 text, the production
formula, to `/output/entry.txt`, creating `/output` if missing. `argv[1]`
optionally redirects the output directory for local checks. The text is
written with `write_text(..., encoding="utf-8")` and has no trailing newline.

## Formula design

- `TEMPLATE` is runnable verbatim: one prompt per scene, with `<scene>`,
  `<MILO>`, `<light>` and `<camera>` fill-ins.
- The Milo clause is repeated word for word on all five scene lines, so the
  cat's design and proportions cannot drift between shots.
- Chain: ComfyUI; SDXL + AnimateDiff-Lightning; 1024x576; 24fps; 28 steps;
  CFG 7; DPM++ 2M; motion 0.8; context 16 with overlap 4; Real-ESRGAN 2x;
  DaVinci Resolve H.264 assembly.
- Lighting ramps slate-blue rain to an amber lantern glow; one slow 35mm move
  per shot, no cuts, so the language stays coherent from the first rainy
  street to the lantern glow.
- Sound is locked across scenes: rain at -24 LUFS; lantern hum 220 Hz;
  A-minor cello at 60 BPM; no voice.
- Per-scene seeds 101/202/303/404/505 are carried on the scene lines.

## Revisions

1. Draft 1: prose formula, about 1109 characters, over budget.
2. Draft 2: compressed to named fields, about 1050 characters.
3. Draft 3: field-per-line layout at 915 characters.
4. Final: Milo clause repeated verbatim on all five scene lines, seeds folded
   into the scene lines, wording tightened into the 900-1000 character band.

## Final verification

- `python3 main.py out` writes `out/entry.txt` at 995 characters of UTF-8
  (995 bytes, ASCII only), inside the gate's 1-1000 limit, with no trailing
  newline. The formula ends with the SOUND line:
  `SOUND: rain -24 LUFS; lantern hum 220 Hz; A-minor cello 60 BPM; no voice.`
- `python3 -m unittest -q test_main.py` passes all 6 tests: length 1-1000,
  UTF-8 round trip, no sentinel left, single LOCK clause, all five scene
  numbers, and the STACK/SOUND lines.
- Authoring note: this editing tool intermittently stripped literal spaces
  from written files, so the source stores the formula with `~` standing in
  for a space and expands it at runtime via `text.replace(chr(126), chr(32))`.
  The emitted entry contains no `~`.
