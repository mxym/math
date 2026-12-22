from fractions import Fraction
from math import lcm
from pathlib import Path
import json
from profile import create,margins
R=((0,0,6),(0,2,4),(2,2,2))
S=((0,0,4),(0,2,2))
assert margins(16,0)==R and margins(16,1)==S
need={(0,x,y)for x in R for y in R if x==R[0] or y==R[0]}|{(1,S[0],S[0])}
got=set()
for f in sorted(Path(__file__).parent.glob('rank42-*.json')):
 w,eps,r,s,d,K=json.loads(f.read_text());r=tuple(r);s=tuple(s)
 assert w==16 and d is None and (eps,r,s) in need-got
 got.add((eps,r,s));k,b,C=create(w,eps,r,s)
 assert len(k)==(117 if eps==0 else 121)
 assert len(C)==(6666 if eps==0 else 9494)
 y=dict((tuple(a),Fraction(v))for a,v in K)
 assert len(y)==len(K) and set(y)<=set(k)
 a=[y.get(x,Fraction(0))for x in k];g=lcm(*(x.denominator for x in a));a=[int(x*g)for x in a]
 assert sum(x*v for x,v in zip(a,b))<0
 assert all(sum(a[i]*v for i,v in c)>=0 for c in C)
 print('PASS:',eps,r,s,len(k),len(C),len(y),flush=True)
assert got==need
