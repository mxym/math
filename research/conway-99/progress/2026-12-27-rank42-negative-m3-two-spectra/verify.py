from pathlib import Path
import sys
d=Path(__file__).resolve().parent
scope={'__name__':'up'}
for name in ('site.py','layouts.py','columns.py','replay.py'):
    exec(compile((d/name).read_text(),name,'exec'),scope)
js=scope['json'];pr=js.loads((d/'prices.json').read_text())
args={int(x)for x in sys.argv[1:]}or None
scope['run'](d,pr,args)
