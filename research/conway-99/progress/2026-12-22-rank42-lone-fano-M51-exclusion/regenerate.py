"""Derive the extra raw339 target in the unchanged public 180-orbit chart."""
from pathlib import Path
import sys
if len(sys.argv)!=3:
    raise SystemExit('usage: python regenerate.py PUBLIC_ONE_FANO_GENERATOR augmented.json')
src, out=map(lambda s:Path(s).resolve(),sys.argv[1:])
s=src.read_text()
a='(2,22,1,1),(3,39,19,19)]'
assert s.count(a)==1
s=s.replace(a,'(2,22,1,1),(3,39,19,19),(3,39,-2,5)]')
sys.argv=[str(src),str(out)]
exec(compile(s,str(src),'exec'),{'__file__':str(src),'__name__':'__main__'})
