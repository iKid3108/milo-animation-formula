import	pathlib
import	sys

ENTRY	=	"""MILO~-~THE~RAIN~LANTERN~FORMULA
TEMPLATE:~"<scene>.~<MILO>.~<light>,~<camera>,~volumetric~rain,~2D~watercolour."
LOCK~(verbatim~in~every~shot):~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
STACK:~ComfyUI;~SDXL~1.0+AnimateDiff-Lightning;~1024x576;~24fps;~28~steps;~CFG~7;~DPM++~2M/Karras;~motion~0.8;~ctx~16/ov~4;~ESRGAN~2x.
SEEDS:~101/202/303/404/505,~fixed~per~scene.
LIGHT:~slate-blue~rain~to~amber~lantern~glow;~CAMERA:~one~slow~35mm~move~per~shot,~no~cuts.
1~street,~push-in~101:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
2~awning~puddle,~tilt-down~202:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
3~gutter,~low~track~303:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
4~lantern~door,~static~404:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
5~lantern~glow,~rack-focus~505:~orange~tabby,~white~bib,~gold~eyes,~notched~ear,~red~collar.
SOUND:~rain~-24~LUFS;~lantern~hum~220~Hz;~A-minor~cello~60~BPM;~no~voice."""

TEXT	=	ENTRY.replace("~",	chr(32))


def	write_entry(output_dir="/output"):
	path	=	pathlib.Path(output_dir)
	path.mkdir(parents=True,	exist_ok=True)
	target	=	path	/	"entry.txt"
	target.write_text(TEXT,	encoding="utf-8")
	return	target


if	__name__	==	"__main__":
	write_entry(sys.argv[1]	if	len(sys.argv)	>	1	else	"/output")
