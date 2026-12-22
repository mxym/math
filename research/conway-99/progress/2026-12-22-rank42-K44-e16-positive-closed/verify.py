from pathlib import Path
from fractions import Fraction
from math import lcm
import json
from profile import create,margins
A=(0,0,4);B=(0,2,2)
assert margins(16,1)==(A,B)
need={(A,B),(B,A),(B,B)};got=set()
for f in sorted(Path(__file__).parent.glob('rank42-*.json')):
 e,r,s,rows=json.loads(f.read_text());r=tuple(r);s=tuple(s)
 assert e==1 and (r,s) in need-got
 got.add((r,s))
 k,b,C=create(16,1,r,s)
 keep=[i for i,t in enumerate(k)if t[0]!='Whist'];ix={j:i for i,j in enumerate(keep)}
 k=[k[i]for i in keep];b=[b[i]for i in keep]
 C=sorted(set(tuple((ix[i],v)for i,v in c if i in ix)for c in C))
 assert len(k)==123 and len(C)==9487
 K={tuple(q):Fraction(y)for q,y in rows};assert len(K)==len(rows) and set(K)<=set(k)
 D=lcm(*(x.denominator for x in K.values()));Y=[int(K.get(q,0)*D)for q in k]
 R=sum(y*v for y,v in zip(Y,b));assert R<0
 assert all(sum(Y[i]*v for i,v in c)>=0 for c in C)
 print('PASS:',r,s,len(k),len(C),len(rows),Fraction(R,D),flush=True)
assert got==need
