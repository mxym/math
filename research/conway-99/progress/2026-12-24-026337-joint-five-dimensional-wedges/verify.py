"""Exact physical norm-26 projective short-pair certificate. No oracle or LP."""
from fractions import Fraction as Q
from itertools import product
from math import ceil

# Finite relation indices: 0=same, 1=opposite, 2+d=otherwise with dot=d mod 7.
K={
 'A': [1,1,Q(3,175),-Q(1,42),-Q(1,300),Q(3,175),Q(3,175),-Q(1,300),-Q(1,42)],
 'B': [1,-1,0,-Q(1,24),Q(1,48),0,0,-Q(1,48),Q(1,24)],
 'C': [1,1,-Q(1,25),0,Q(1,50),0,0,Q(1,50),0],
 'D': [1,-1,0,0,-Q(1,50),0,0,Q(1,50),0],
 'I': [1]*9,
}
def dot(x,y): return sum(a*b for a,b in zip(x,y))%7
def rel(x,y):
 if x==y:return 0
 if all((a+b)%7==0 for a,b in zip(x,y)):return 1
 return 2+dot(x,y)
def verify_psd():
 F=[v for v in product(range(7),repeat=6) if dot(v,v)==5]
 assert len(F)==16856
 x=F[0]
 rx=[rel(x,u) for u in F]
 counts=[rx.count(i) for i in range(9)]
 assert counts==[1,1,2450,2352,2400,2450,2450,2400,2352]
 Ps=[]
 for k in range(9):
  y=F[rx.index(k)];T=[[0]*9 for i in range(9)]
  for a,z in zip(rx,F):T[a][rel(y,z)]+=1
  assert [sum(v) for v in T]==counts
  Ps.append(T)
 for name,v in K.items():
  sq=[sum(T[i][j]*v[i]*v[j] for i in range(9) for j in range(9)) for T in Ps]
  assert sq[0]>0 and all(sq[k]==sq[0]*v[k] for k in range(9))
  assert all(v[rel(x,tuple(-a%7 for a in F[rx.index(k)]))]==v[1]*v[k] for k in range(9))
  print(name,'kernel square multiplier',sq[0])

def harmonic(a,l):
 if l==0:return Q(1)
 x=Q(a,26);p,q=Q(1),x
 for k in range(2,l+1):
  p,q=q,((2*k+40)*x*q-(k-1)*p)/(k+41)
 return q


def rankdet(G):
 m=len(G); a=[list(v) for v in G];p=0;ds=1
 # symmetric Gram diagonalisation over F7 with congruence pivots, including x±y swap
 while p<m:
  hit=next((i for i in range(p,m) if a[i][i]%7),None)
  if hit is None:
   M=next(((i,j) for i in range(p,m) for j in range(i+1,m) if a[i][j]%7),None)
   if M is None:break
   i,j=M
   for k in range(m):a[i][k]=(a[i][k]+a[j][k])%7
   for k in range(m):a[k][i]=(a[k][i]+a[k][j])%7
   hit=i
  if hit!=p:
   a[p],a[hit]=a[hit],a[p]
   for v in a:v[p],v[hit]=v[hit],v[p]
  v=a[p][p]%7;ds=ds*v%7;iv=pow(v,-1,7)
  for i in range(p+1,m):
   for j in range(p+1,m):a[i][j]=(a[i][j]-a[i][p]*a[p][j]*iv)%7
  p+=1
 return p,ds

def finite_checks():
 # c=5 center chosen. d'=d-3c in the finite orthogonal parent.
 for nf,nd in [(5,0),(0,5),(3,3),(4,2)]:
  from itertools import combinations
  E=list(combinations(range(nf+nd),2));ns=0
  for vals in product(*[(4,) if i<nf else (3,) if nf==0 else (2,3,5) for i,j in E]):
   n=nf+nd;G=[[0 if i!=j else 0 if i<nf else 6 for j in range(n)] for i in range(n)]
   for (i,j),b in zip(E,vals):G[i][j]=G[j][i]=b
   k,det=rankdet(G);assert k>5 or (k==5 and det in [1,2,4]),(nf,nd,G,k,det)
   ns+=1
  print('excluded Gram',nf,nd,ns)
 # F4 Gram determinant and projection of a D' pairing 4 against each F.
 G=[[0 if i==j else 4 for j in range(4)] for i in range(4)]
 assert rankdet(G)[0]==4 and rankdet(G)[1] in [1,2,4]
 assert all((sum(row)*5)%7==4 for row in G)
 assert (4*5*4)%7==3 and (6-3)%7==3
 assert {(3+i*3+3)%7 for i in (-1,1)}=={2,3}
keys=[(0,'A'),(1,'B'),(2,'A'),(2,'C'),(2,'I'),(3,'B'),(3,'D'),(4,'A'),(4,'I'),(6,'I')]
sp=list(map(Q,'0.00076803311249 0.09359101428071 0.64453860719347 0.21700157401727 0.17378322984207 2.03533930499326 1.63762778508254 4.52698656698739 3.47424303619463 15.87764347652914'.split()))
weights=list(map(Q,'0.00633547000781 0.12822576390176 0.01092184205339 0.00693855442356 0.02232549559618 0.00297673274616 0.00031893565137'.split()))
def lin(r):
 f=int(r==7);d=int(r==8)
 v=[-2*f,3*f,-2*f-Q(8,3)*d,-56*f-4*d]
 for u,vv,k in [(2,1,12),(3,1,16)]:
  v.append((u*u-(2*k+1)*u)*f+(vv*vv-(2*k+1)*vv)*d)
 v.append(sum((2*t*w*w-Q((2*460+1)*t*w,26))*j for t,w,j in ((7,8,f),(8,7,d))))
 return sum(x*y for x,y in zip(weights,v))
def wcoef(t,u,b):
 ff=int(t==u==7);fd=int(t==7 and u==8);dd=int(t==u==8)
 bad=int(ff and b!=4 or fd and b!=-3 or dd and b not in (-2,6,8))
 v=[ff*int(b!=4), ff*(3 if b!=4 else -1),bad+Q(1,3)*dd,
    fd*int(b!=-3)+dd*int(b%7 in (2,3))+4*ff*int(b!=4)+8*ff+Q(1,3)*dd]
 for wf,wd in ((2,1),(3,1)):v.append({7:wf,8:wd}[t]*{7:wf,8:wd}[u])
 v.append(b*{7:8,8:7}[t]*{7:8,8:7}[u])
 return sum(x*y for x,y in zip(weights,v))
def main():
 verify_psd();finite_checks();assert min(weights+sp)>0
 ans={};ta={}
 for t,u,ab in ((7,7,(1,2,4)),(7,8,(0,1,2,3,4,6)),(8,8,(0,1,2,3,4,5,6,8))):
  for b in set(list(ab)+[-v for v in ab]):
   if (t,u,b)==(7,7,-4):continue
   r=t+u-b;ta[r]=max(ta.get(r,0),(1+int(b==0))*wcoef(t,u,b),0)
 for a in range(20):
  for c in [2+a%7]+([0] if a%7==5 and a!=19 else [1] if a%7==2 else []):
   r=26-a;ans[a,c]=int(r<=17)-sum(w*harmonic(a,l)*K[kn][c] for w,(l,kn) in zip(sp,keys))-lin(r)-ta.get(r,0)
 s=min(w for (a,c),w in ans.items() if a!=17)
 e=max([Q(0)]+[s-w for (a,c),w in ans.items() if a==17])
 j=max(0,wcoef(7,7,-4))
 cons=[8,0,Q(32,3),134,12*13,16*17,Q(460*461,26)]
 diagonal=s+sum(sp)+sum(w*c for w,c in zip(weights,cons))
 M=69080;val=(s*M**2-diagonal*M)/2;print('s,d,e,j',s,diagonal,e,j,'M',M,'value',val,float(val),'ceil',ceil(val))
 assert len(ans)==25 and 2*s*M>diagonal and min(ans[a,c]+(e if a==17 else 0) for a,c in ans)>=s
 assert ceil(val)==994882
 print('PASS')
if __name__=='__main__':main()
