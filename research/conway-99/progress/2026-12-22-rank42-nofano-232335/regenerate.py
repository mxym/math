"""Generate the no-Fano overlap-one chart from the public one-Fano source."""
from pathlib import Path
import sys
if len(sys.argv)!=3:
    raise SystemExit('usage: python regenerate.py PUBLIC_ONE_FANO_GENERATOR chart.json')
src,out=map(lambda s:Path(s).resolve(),sys.argv[1:])
s=src.read_text().split('\nsh={')[0]
repl={
 's=15; g=9*s-44':'s=1; g=9*s-44',
 'if (a,t)==(2,22)and d not in (1,s,22):continue':
 'if (a,t)==(2,22)and d not in (1,8,22):continue',
 'if (a,t)==(2,22)and (d,e)not in ((s,22),(22,s),(1,1)):continue':
 'if (a,t)==(2,22)and 22 in (d,e) and (d,e) not in ((s,22),(22,s)):continue',
 'tt=[(1,1,0),(22,s,s),(s,22,s)]':
 'tt=[(i,j,t) for i in (1,8) for j in (1,8) for t in (0,1)]+[(22,1,1),(1,22,1)]',
 'eq(both(0,14,7,-7),1)':'eq(tot(0,14),0)',
}
for a,b in repl.items():
    assert s.count(a)==1,a
    s=s.replace(a,b)
s+='''
T={(2,22):red(tot(2,22)),(2,32):red(tot(2,32)),(3,35):red(tot(3,35))}
assert (N,rk,len(free),len(irs))==(187,159,28,242)
J={'orbits':N, 'rank':rk, 'n':len(free), 'rows':[[str(c) for c in r] for r in irs],
   'names':[None]*len(im)+[os[i] for i in vm],
   'targets':{str(k):[str(c) for c in v] for k,v in T.items()}}
Path(sys.argv[1]).write_text(json.dumps(J,separators=(',',':')))
'''
sys.argv=[str(src),str(out)]
exec(compile(s,str(src),'exec'),{'__file__':str(src),'__name__':'__main__'})
