from pathlib import Path
from fractions import Fraction
import runpy
p=Path(__file__).resolve().parent
roots=runpy.run_path(str(p/'roots.py'))
assert [roots['f'](s)for s in range(1,8)]==[0,0,0,0,2,3,8]
z,rows=roots['ledger']()
assert all(0<=g<=102 for _,_,_,_,g in rows)
assert all(4*g<=160+25*b if e==1 else 8*g<=216+63*b for e,n,b,d,g in rows)
assert all(4*g<=160*e+25*b for e,n,b,d,g in rows)
assert all(g<=74+2*b for e,n,b,d,g in rows)
assert all(g<=90+2*(b-8) for e,n,b,d,g in rows)
for e in [1,2]:
 h=[]
 for b,g in sorted(z[e].items()):
  while len(h)>=2:
   b0,g0=h[-2];b1,g1=h[-1]
   if (g1-g0)*(b-b1)>(g-g1)*(b1-b0):break
   h.pop()
  h.append((b,g))
 print('e=',e,'lattice upper hull',h)
 assert h==[(0,(40 if e==1 else 27)),(8,90),(14,102),(18,102),(42,78)]
for F,lo in [(0,298),(1,258),(2,218)]:
 assert 80*(lo-2)+3150*F<4*5930<=80*lo+3150*F
print('PASS: exact finite 022 receiver classes;',len(rows),'integral necessary stock rows; 4J<=80 E230+3150F; minima by F=0/1/2 are 298/258/218.')
