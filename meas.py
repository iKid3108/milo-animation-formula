import	sys
sys.path.insert(0,	"/root/mf-digit/milo-build")
import	main
t	=	main.TEXT
print("chars",	len(t),	"bytes",	len(t.encode("utf-8")),	"in_range",	900	<=	len(t)	<=	1000)
for	line	in	t.split(chr(10)):
	print(len(line),	line)
