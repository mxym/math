from fractions import Fraction as F
from functools import cache
from collections import Counter,defaultdict
from itertools import product,combinations
from math import comb
def C(n,k):return comb(n,k)if 0<=k<=n else 0
@cache
def phi(n,w,k,z):
 val=C(w,z)*C(n-w,w-z)
 if not val:return F(0)
 return F(sum((-1)**(d-z)*C(d,z)*C(w-k,d-k)*C(n-d-k,w-d) for d in range(z,w+1)),val)
def enum():
 src={0,1};occ=defaultdict(list)
 for uid in combinations(range(4),2):
  U=set(uid);nl=sorted(src&U);sm=sorted(set(range(4))-(src|U));k=len(nl)
  for a in product(range(1,6),repeat=k):
   for bb in product(range(2),repeat=k):
    zz=sum(bb)+(k==2)
    for u,oo in product(range(4),range(7)):
     z=sum(a)+zz+u+oo
     if z!=1 and z!=8 and not(k==2 and a==(5,5)and bb==(1,1) and u==3 and oo==6):continue
     if z!=22 and any(not ((1 if z==1 else 3)<=zz+x<=(1 if z==1 else 4))for x in a):continue
     for nn in range(min(4,u+oo)+1):
      if u+oo-nn>5:continue
      key=(k,tuple(sorted(a)),tuple(sorted(bb)),u,oo,nn)
      if z==22 and nn!=4:continue
      local=tuple((('L',a[nl.index(i)]) if i in nl else ('S',bb[sm.index(i)]) if i in sm else ('N',0))for i in range(4))
      occ[key].append((uid,local))
 return occ
def getbase(occ):
 # Average simultaneously over the four original host names. Equivalently sum over all placements of one tagged representation signature at the fixed first type T={0,1}.
 cols=list(occ);di=cols.index((2,(5,5),(1,1),3,6,4));print('NCOLS',len(cols),flush=True)
 comp=[]
 for xs in [(a,b)for a in range(5)for b in range(a,5)]:
  for b0 in range(3):
   fo=sum(x>0 for x in xs)+b0;nf=4-fo;wf=2-sum(x>0 for x in xs)
   for kj in range(min(wf,nf-wf)+1):
    d={}
    for a in set([xs,xs[::-1]]):
     for ss0 in combinations((2,3),b0):
      for ix,key in enumerate(cols):
       k,L,S,_,_,_=key
       for U,local in occ[key]:
        if any(x and local[j][0]!='L' for j,x in enumerate(a)) or any(local[j][0]!='S' for j in ss0):continue
        pr=phi(nf,wf,kj,k-sum(x>0 for x in a))
        for j,x in enumerate(a):
         if x:pr*=phi(9,5,x,local[j][1])
        for j in ss0:pr*=phi(3,1,1,local[j][1])
        d[ix]=d.get(ix,F(0))+pr/len(occ[key])
    tag=(xs,b0,kj);rr=[v/d[di] for v in [d.get(i,0)for i in range(len(cols))]]
    comp.append((tag,rr))
 return cols,di,comp
def project(occ,cols):
 # Axes: 1, f, C0..3 (negative), all 19 marked stations d_x.
 # s is redundant over these and p, and is intentionally not another independent coordinate.
 pts=[('p',())]+[('S',(i,j))for i in range(4)for j in range(3)]+[('X',ij)for ij in combinations(range(4),2)]
 def old(p):
  k,d=p
  return tuple(1 if k=='p'else int(i!=d[0])if k=='S'else int(i in d)for i in range(4))
 hs=[-9,1,2,2,2,2]+[1]*len(pts);N=len(hs);M=[[F(0)]*N for _ in range(N)]
 for j in range(N):M[0][j]=-11*hs[j]
 M[1][1]=37
 for i in range(4):
  M[1][2+i]=-10
  for j in range(i,4):M[2+i][2+j]=22 if i==j else 8
 for i,p in enumerate(pts):
  j=6+i;M[1][j]=2+7*int(p[0]!='X')
  for z,b in enumerate(old(p)):M[2+z][j]=4-7*b
  for k,q in enumerate(pts[i:],i):
   val=23 if i==k else 2
   if p[0]==q[0]=='X':
    if i==k:val=F(53,2)
    elif not set(p[1])&set(q[1]):val=F(-3,2)
   M[j][6+k]=val
 A=[[F(M[min(i,j)][max(i,j)])for j in range(N)]for i in range(N)]
 def occvec(mask,choices):
  return [-22,4]+[8 if j in mask else 1 for j in range(4)]+[4-7*int((p[0]=='X'and set(p[1])==set(mask))or(p[0]=='S'and choices.get(p[1][0])==p[1][1]))for p in pts]
 src=(0,1);b=occvec(src,{2:0,3:0})
 # Positive definite 25-column chart. All diagonalization and the final identity are rational.
 P=[row+[F(z)]for row,z in zip(A,b)]
 for j in range(N):
  q=P[j][j];assert q>0
  P[j]=[v/q for v in P[j]]
  for k in range(N):
   if k!=j and P[k][j]:
    d=P[k][j];P[k]=[u-d*v for u,v in zip(P[k],P[j])]
 coeff=[row[-1]for row in P]
 assert [sum(c*x for c,x in zip(coeff,r))for r in A]==b
 vals=[]
 for key in cols:
  U,L=occ[key][0];U=set(U)
  choices={i:(0 if L[i][0]=='S'and L[i][1]else 1)for i in range(4)if i not in U}
  vv=occvec(U,choices);be=sum(c*x for c,x in zip(coeff,vv))
  k,a,b0,x,o,n=key
  vals.append(sum(a)+sum(b0)+int(k==2)+x+o-be)
 norm=vals[cols.index((2,(5,5),(1,1),3,6,4))];assert norm>0
 return [x/norm for x in vals]
def verify():
 occ=enum();cols,di,bas=getbase(occ);rows=dict(bas);M=project(occ,cols)
 bank=[[[[0,0],0,1],0,2127341],[[[0,0],0,2],0,1127341],[[[0,0],1,0],0,1118602],[[[0,0],1,1],0,3076155],[[[0,1],0,0],0,2097378],[[[0,3],0,0],0,5393258],[[[0,0],0,1],1,5243446],[[[0,0],0,2],1,5243446]];P=[F(0)for _ in cols]
 for (xs,b,k),pow0,w in bank:
  q=rows[tuple(xs),b,k];w=F(1001*w,10**9)
  for i in range(len(P)):P[i]+=w*q[i]*M[i]**pow0
 z=max(x for i,x in enumerate(P)if i!=di);bd=1+P[di]
 print('Pairs',len(cols),'compressed',len(set((k,aa,bb,sum(aa)+sum(bb)+(k==2)+xx+oo)for k,aa,bb,xx,oo,n in cols)))
 print('Positive prices:',len(bank),'offdiagonal max:',z,'upper:',bd)
 assert z<=-1 and bd<27
if __name__=='__main__':verify()
