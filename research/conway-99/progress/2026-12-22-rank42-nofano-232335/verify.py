"""Verify the overlap-one six-count identity on every rational coordinate."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
P=Path(__file__).resolve().parent
C=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else P/'chart.json').read_text())
assert (C['orbits'],C['rank'],C['n'],len(C['rows']))==(187,159,28,242)
R=[list(map(Q,row)) for row in C['rows']]
M,X,Y=[list(map(Q,C['targets'][k]))for k in ('(2, 22)','(2, 32)','(3, 35)')]
E=[(191,(-2,32,-8,-8),1),(192,(-2,32,-8,-1),2),(193,(-2,32,-1,-1),1),
   (201,(-3,35,-12,-12),1),(221,(-3,35,-12,-5),2),(222,(-3,35,-5,-5),1)]
assert all(tuple(C['names'][i])==key for i,key,a in E)
u=[sum(R[i][j]*a for i,key,a in E) for j in range(29)]
assert u==[a+b for a,b in zip(X,Y)]
assert [6*a+b for a,b in zip(M,u)]==[0]*28+[313]
assert [d for d in range(-5,21) if d%7==1]==[1,8,15]
assert 32+22-2*15==24 and 24+23-2*14==19
assert [d for d in range(-1,19) if d%7==5]==[5,12]
assert (9*32-11*4)%7==(9*35-11*9)%7==6
assert 8*(313-6*52)==8
print('PASS 187/159/28, all six angular populations add to W232+W335=313-6M.')
