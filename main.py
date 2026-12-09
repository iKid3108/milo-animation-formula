"""Entry for Scene-Locked: The Milo Animation Formula.

Run it and it writes one text, the animation formula, to /output/entry.txt
(the directory is created if missing). argv[1] overrides the output directory
and is only meant for local checks, such as the temp dir test_main.py passes.

The formula is stored with `~` standing in for a space so the entry text keeps
its word gaps under any editor; the sentinel is expanded at runtime, so the
emitted file is plain UTF-8 prose with no `~` in it.
"""
import pathlib
import sys

ENTRY = """MILO~FORMULA
TEMPLATE:~"<scene>.~<MILO>.~<light>,~<camera>,~slate-blue~night,~volumetric~rain,~2D~watercolour."
MILO~(verbatim~every~scene):~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
STACK:~ComfyUI;~SDXL+AnimateDiff-Lightning;~1024x576;~24fps;~4s;~28~steps;~CFG~7;~DPM++~2M;~motion~0.8;~ctx~16/ov~4;~ESRGAN~2x;~seed~fixed/scene.
LIGHT:~slate-blue~rain~to~amber~lantern~key,~rising~scene~to~scene;~CAMERA:~one~slow~dolly~move~per~shot,~no~cuts.
1~street,~push-in~101:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
2~awning~puddle,~tilt-down~202:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
3~gutter~crossing,~low~tracking~shot~through~reflections~303:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
4~lantern~door,~static~404:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
5~face~in~lantern~glow,~rack-focus~2700K:~<MILO>.
SOUND:~rain~bed~-24~LUFS;~lantern~hum~220~Hz,~+2~dB/scene;~A-minor~cello~60~BPM;~no~voice."""

TEXT = ENTRY.replace("~", chr(32))


def write_entry_file(output_dir="/output"):
    """Write the formula to <output_dir>/entry.txt and return its path."""
    path = pathlib.Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    target = path / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry_file(sys.argv[1] if len(sys.argv) > 1 else "/output")
