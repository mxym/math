"""Replay both 37-site shore moments and the signed physical exclusions.
Arguments: NATIVE_SEVEN_TEN_DIR ORIGINAL_NATIVE_PAIR_DIR.
"""
from pathlib import Path
from collections import Counter
import sys
shore, native = map(Path, sys.argv[1:]); assert len(sys.argv)==3
src=(shore/'verify.py').read_text()
entry="for n,k in ((38,7),(40,8),(42,9),(44,10)):run(n,k)"
assert src.count(entry)==1
src=src.split(entry)[0]
assert src.count("assert not ns['GO']")==1
src=src.replace("assert not ns['GO']", "return ns['GO']")
sys.argv=['verify.py',str(native)]
ns={};exec(compile(src,str(shore/'verify.py'),'exec'),ns)
R=ns['run'](37,6);W=ns['wedges'](37)
assert len(R)==14424 and Counter(h for h,e,t,m,f in R)==Counter({12:14073,13:351})
P={l:{(e,t) for h,e,t,m,f in R if h==14-l} for l in range(3)}
assert not P[0] and len(P[2])==67 and min(e for e,t in P[2])==110
assert P[1]=={(114,12),(115,12),(115,13),(116,13),(116,14),(117,14),(117,15),(118,14),(118,15),(118,16)}
E={(a,l):{e for e,aa,ll,ji,jo,v in W if (a,l)==(aa,ll)} for a in (0,1) for l in range(3-a)}
assert {(e,t) for e,t in P[1] if e in E[1,1]}=={(114,12),(115,12),(115,13)}
# R counts for a pair of zero anchors: two heights i,j; t outer negative
# common sites, and b inner nonzero common sites. Exterior has l negative
# and no positive; a remaining interior common sign may be either sign.
for a,l in [(0,1),(1,1)]:
 h=2-a-l; r=11-h
 poss=set()
 for i in range(3):
  for j in range(3):
   for t in range(l+1):
    for bn in range(h+1):
     for bp in range(h-bn+1):
      nr=17-l-(i+j+4-2*t-bn)
      pr=6-(i+j-bp)
      zr=r-nr-pr
      if min(nr,pr,zr)<0:continue
      poss.add((pr,nr,zr))
 expect=(2,8,0 if a==0 else 1)
 assert poss=={expect}
 pr,nr,zr=expect
 vmax=6*pr+1+6*zr+zr*(zr-1)//2
 rows=[(e,ji,jo,v) for e,aa,ll,ji,jo,v in W if (aa,ll)==(a,l) and any(e==ee for ee,tt in P[l])]
 assert rows
 for e,ji,jo,v in rows:
  assert e==(100-ji-2*jo+v if a==0 else 93-2*jo+v)
  assert v>vmax
 print('zero anchor obstruction',a,l,expect,'R-edge upper',vmax,'necessary lower',min(x[-1] for x in rows))
# All-negative anchors cannot fit. At most one other negative sees p or q.
for a,l in [(0,1),(0,2),(1,1)]:
 assert 17-l-2>11-(2-a-l)+1
print('PASS: no internal-only common neighborhood; m2 anchors are nonadjacent, never negative, and a zero pair requires both common sites outside.')
