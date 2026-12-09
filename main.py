"""Entry for Scene-Locked: The Milo Animation Formula.

Running this writes one text, the animation formula, to /output/entry.txt
(the directory is created if missing). argv[1] overrides the output directory
and is only meant for local checks.
"""
import pathlib
import sys

ENTRY = """MILO FORMULA
TEMPLATE: "<scene>. <MILO>. <light>, <camera>, volumetric rain, watercolour."
MILO (verbatim each scene): orange tabby, white bib, gold eyes, notched ear, red collar.
STACK: ComfyUI; SDXL+AnimateDiff-Lightning; 1024x576; 24 fps; 28 sampler steps; CFG 7; DPM++2M; motion0.8; ctx 16/ov 4; ESRGAN2x;seed/scene
LIGHT: slate-blue rain to amber lantern key, rising; CAMERA: slow dolly move per shot, no cuts.
1 street, push-in 101: orange tabby, white bib, gold eyes, notched ear, red collar.
2 awning puddle, tilt-down 202: orange tabby, white bib, gold eyes, notched ear, red collar.
3 gutter crossing, low tracking shot through reflections 303: orange tabby, white bib, gold eyes, notched ear, red collar.
4 lantern door, static 404: orange tabby, white bib, gold eyes, notched ear, red collar.
5 face in lantern glow, rack-focus 2700K 505: orange tabby, white bib, gold eyes, notched ear, red collar.
SOUND: rain -24 LUFS; lantern hum 220 Hz, +2 dB/scene; A-minor cello 60 BPM; no voice."""


TEXT = ENTRY


def write_entry_file(output_dir="/output"):
    """Write the formula to <output_dir>/entry.txt and return its path."""
    path = pathlib.Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    target = path / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry_file(sys.argv[1] if len(sys.argv) > 1 else "/output")