from pathlib import Path
import sys
from fractions import Fraction as F
import hashlib,runpy
ROOT=Path(__file__).resolve().parent
p=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT.parent/'2027-01-02-native339-no-three-leaf-prisms'/'census.py'
qref=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else ROOT.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b27ddb0a91b330646bcefaed3b07fc5509a6baa6f52537408b2bb25a115f8e55'
sys.argv=[str(p),str(qref)]
exec(p.read_text().split('prev=')[0],globals())
from collections import Counter
def nrows(n,f):
 for row in g['rows'](n,f):
  _,_,U,dlt,d,M,a,q,gen,c,old,il,_=row;k=c-2*a;h=M-a-k;j=k-h;x=gen-k
  bmax=min(old,local(a,x,j,h,q)); budget=21700*n-14992136-25064*(2-2*f)
  qmax=min(g['ev'](g['q0'],(1,692-n,2-2*f,U-323,dlt))-d,(budget-4753*dlt-588*d)//4753)
  H=F(3023,77)+F(453,539)*(2-2*f)-F(340,539)*(n-702)+F(9,44)*dlt
  for Q in range(q,min((d-c)//2+q,qmax)+1):
   lo=max(gen,il,-((-H.numerator)//H.denominator)-Q)
   for b in range(bmax+1):
    hi=min(2*b+gen+min(dlt-M,2*(d-c-2*(Q-q))),2*b+2*d-4*Q)
    if lo<=hi:yield row,Q,lo,hi,b
z=list(nrows(702,1));assert len(z)==32 and all(u[0][6]==14 and u[-1]==17 and u[0][2]==323 for u in z) and Counter(t[0][3] for t in z)=={42:20,44:12}
print('702 residual: 32 permitted integer bins; all require B6=17, a=14, U=323. Not realizations.')
for B0 in [False]:
 out=[]
 for f,old in enumerate([704,702,699,697,695,693,690,688,686]):
  for n in range(old,old+30):
   z=next((r for r in nrows(n,f) if not B0 or r[-1]==0),None)
   if z:print('first',B0,n,f,'U delta d M a etc',z,flush=True);out.append(n);break
 assert out==[705,702,700,698,696,693,690,688,686];print('RESULT',out,flush=True)

