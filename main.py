import pathlib
import sys

ENTRY = """MILO: THE RAIN LANTERN FORMULA
LOCK: paste this exact clause, word for word, into all five scene prompts: Milo: small orange tabby, white bib, gold eyes, notched left ear, red collar.
TEMPLATE: "<scene>, <light>, <camera>, wet slate-blue night, volumetric rain, soft 2D watercolour." Negative: extra limbs, morphing, text.
STACK: ComfyUI; SDXL 1.0 + AnimateDiff-Lightning; 1024x576; 24fps; 4s; 28 steps; CFG 7; DPM++ 2M/Karras; motion 0.8; ctx 16/overlap 4; ESRGAN 2x; Resolve H.264.
SEEDS: seed = 41100 + 100 x scene (41200..41600); fixed per scene, reused every re-render.
LIGHT: slate-blue rain to amber lantern key, rising scene to scene; CAMERA: one slow 35mm move per shot, no cuts.
SCENES: 1 rainy street, wide push-in: <MILO>. 2 awning puddle, macro tilt-down: <MILO>. 3 gutter crossing, low track: <MILO>. 4 lantern door, static medium: <MILO>. 5 face in lantern glow, rack-focus 2700K: <MILO>.
SOUND: rain bed -24 LUFS; lantern hum 220 Hz, +2 dB/scene; A-minor cello, 60 BPM; no voice."""


def write_entry(output_dir="/output"):
    path = pathlib.Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    target = path/ "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry(sys.argv[1] if len(sys.argv) > 1 else "/output")
