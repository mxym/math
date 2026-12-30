"""Full-rank38 prices, no slice or absent/present marker rows used."""
from fractions import Fraction as F
from pathlib import Path
import runpy,json
P=Path(__file__).resolve().parent
S=runpy.run_path(str(P/'source.py'))
r,k,o,L,D,N,ar,T,Fa,g,*_=S['matrices'](True)
assert 'B0'not in k
for j in (258,331,1151):k['nativeNull/'+str(j)]=r['atom'+str(j)]
J=ar['C222']; H=ar['G222']; B=ar['G337']
I=2772*o-g-8*D; U=H-2*Fa; V=344*(ar['W123']-ar['C123'])-14*Fa
tar={'T':6508*T+86754*N+6954955*o-13864256*J-12906*I-29806*(54*o-Fa)-76022*(141*o-D)-65323*U-18600*V,
     'BplusT':19*(B+T)+422*N-18620*J-175*Fa-1311556*o-43*I-80*U-24*V}
rows=json.loads((P/'permanent.json').read_text())
assert set(rows)==set(tar)
for nm,goal in tar.items():
 res=0*o;used=set()
 for ty,tag,wt in rows[nm]:
  assert ty in ('e','i') and (ty,tag)not in used;used.add((ty,tag))
  assert tag.startswith(('atom','[','(', 'nonneg(', 'nativeNull/')) or tag in ('eqpsi','fullGcap','rawedgebase')
  v=F(wt);assert v and(ty=='e'or v>0)
  res+=v*(k if ty=='e'else r)[tag]
 assert len(goal)==len(res)==221 and all(a==b for a,b in zip(goal,res))
 print(nm,len(used),'permanent rows: exact identity on 221 coordinates')
def ceilq(n,d):return -((-n)//d)
print('no018 min T for J=1..5 with H-2F>=J:',[ceilq(13929579*j-6954955,6508) for j in range(1,6)])
