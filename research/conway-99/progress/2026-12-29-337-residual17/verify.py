from fractions import Fraction as F
from pathlib import Path
import importlib.util,sys,json
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'tariffs'
spec=importlib.util.spec_from_file_location('mixed',base/'verify.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
v=m.run();terms=json.loads((base/'mixed.json').read_text())['6,2']
def H(k,u,r,t):return sum(w*v(tuple(tag),k,u,r,t) for tag,w in terms)
s=-max(H(k,u,r,t)for k in range(1,5)for u in range(k+1)for r in range(18,31) if r<=32-u and abs(26-r-F(14*u+7*k,8))<=F(31,2)for t in [(26-r)%7]+([7]if (26-r)%7==5 else [8] if (26-r)%7==2 else []))
assert s>0
for k in range(1,5):
 for u in range(k+1):
  assert 1+H(k,u,17,2)/s<4
  assert 1+H(k,u,17,8)/s<0
def beta(a,b):
 q,t=divmod(a,b);return (b-t)*q*q+t*(q+1)**2
for typ,T,diag,groups in [('two-double',25,22,[(71,-20)]),('one-double',44,22,[(16,1),(68,-19)]),('unit-one-remote-root',15,21,[(17,1),(65,-18)]),('unit-both-remote-roots',7,20,[(65,-18)])]:
 n=T+1;L=sum(beta(n*t,b) for b,t in groups);R=(diag-17)*n*n+17*n
 assert L>R;print(typ,T,L,R)
p=F(235538600533,2789345);B=86373
for n,L in [(0,391523),(50,346553),(100,301684),(200,212249),(300,123218),(400,34591),(439,136)]:
 U=B-2*n;v=2*F(U**2,99)-1689*U-1690*(B-p)
 assert 4*U>99*(1689+1690) and -(-v//4)==L
 print(n,L)
print('PASS')
