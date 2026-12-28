from fractions import Fraction as F
from pathlib import Path
import json,math,sys
P=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parent.parent/'2026-12-28-first-entry-020-337-trade'
b=[]
for c,l in [(23,100),(124,20),(124,24)]:
 s=json.loads((P/('priced20-%d-%d.json'%(c,l))).read_text())
 nu,=[F(v)for typ,k,v in s['rows'] if typ=='i' and k=='mx20twice']
 b.append((F(s['value']),l-F(c-1,2)*nu,nu))
def low(L):
 a,r=divmod(L,6);q=(L**2-r*(a+1)**2-(6-r)*a*a)//2
 return max([0]+[math.ceil(R-k*L-nu*q) for R,k,nu in b])
print([low(i) for i in (112,113,114,115)]);assert min(low(i)for i in range(115))>=1 and low(115)==0
