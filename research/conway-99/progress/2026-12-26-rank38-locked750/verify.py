#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys
def geom():
 n=14
 eye=[tuple(F(i==j)for j in range(n)) for i in range(n)]
 s,t,u,v,r,w,z,a,c,b,g,A,C,X=eye
 def comb(*ts):return tuple(sum(F(x)*row[j]for x,row in ts)for j in range(n))
 def zero(q):return q==(F(0),)*n
 # Every pair is (left hand row, constant lower bound). The first five are equalities.
 eq=[(comb((4,w),(-1,s)),10),(comb((3,z),(-1,t)),-10),(comb((4,u),(-1,w),(-1,a),(-1,b),(-1,g),(-10,A)),0),(comb((4,v),(-1,z),(-1,c),(-2,g),(-10,C)),0),(comb((4,r),(-4,A),(-2,C),(-8,X)),0)]
 pos=[(comb((1,u),(-1,w)),0),(comb((1,u),(-1,b)),0),(comb((1,v),(-1,g)),0),(comb((2,u),(-2,w),(-1,a)),0),(comb((2,v),(-2,z),(-1,c)),0),(t,30),(s,50),(comb((6,C),(24,X),(-4,r)),-4),(c,0)]
 em=[F(21,2),1,-9,0,F(45,2)];pm=[33,9,9,9,F(3,2),2,F(25,2),F(15,2),F(3,2)]
 assert all(q>=0 for q in pm);rows=eq+pos;weights=em+pm
 assert comb(*[(v,k)for v,(k,b0)in zip(weights,rows)])==comb((2,s),(1,t),(24,u),(12,v),(60,r))
 assert sum(v*b0 for v,(k,b0)in zip(weights,rows))==750
 print('PASS: exact locked-edge lower bound 750; 14 coordinates and 9 nonnegative multipliers')
def stock(src,args,old,oldcert,cert):
 assert hashlib.sha256(src).hexdigest()=='b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'
 src=src.decode();key='    seen=set()';assert src.count(key)==1
 src=src.replace(key,'    return R,K,so,eq,rows,N,D,o\n'+key)
 ns={'__name__':'nine_parent'};exec(compile(src,'pinned-parent','exec'),ns)
 R,K,so,eq,rows,N,D,o=ns['verify'](*args,old,oldcert,[])
 for key in ('Ylo','upperIso','holes'):R[key]=rows[key];so.add(key)
 K['Nfive']=N-5*o;eq.add('Nfive');total=o*0
 for kind,names,d in [('i',so,R),('e',eq,K)]:
  assert len(dict(cert[kind]))==len(cert[kind])
  for key,x in cert[kind]:
   w=F(x);assert key in names and (kind=='e' or w>0)
   total+=w*d[key]
 v=F(cert['v']);assert v==F(172478239,446184) and D-total==v*o and len(o)==221
 print('PASS: D >=',v,'hence 387 when N=5;',len(cert['i']),len(cert['e']),'positive/signed on all 221 original coordinates')
if __name__=='__main__':
 geom()
 if len(sys.argv)>1:
  h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificate.json').read_text()))