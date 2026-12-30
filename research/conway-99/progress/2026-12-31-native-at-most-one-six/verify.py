from pathlib import Path
from itertools import combinations,permutations,product
from math import gcd
import json,sys
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from gram import sch
PS=[None]+list(permutations(range(3)))
def profile(p):
 if p is None:return {0:35,63:1,**{1<<i|8<<j:7 for i,j in product(range(3),repeat=2)}}
 q={0:36,**{1<<i|8<<j:(6 if p[i]==j else 7)for i,j in product(range(3),repeat=2)}}
 for i in range(3):q[63^(1<<i)^(8<<p[i])]=1
 return q
def adj(i,j):return i!=j and(i//3==j//3 or(i//6!=j//6 and i%3==j%3!=2))
H=[[22 if i==j else -5 if adj(i,j)else 4 for j in range(12)]for i in range(12)];U=[[(7*v+44)//9 for v in r]for r in H];energy,den,rk=sch(H);assert rk==10
def source(i,j):
 q,p=profile(PS[i]),profile(PS[j]);K=[];cap=[];assert sum(q.values())==sum(p.values())==99
 for a,b in product(q,p):
  m=a|(b<<6);v=energy(m)
  if v is None:continue
  K.append(m);h=min(q[a],p[b]);cap.append(min(h,27*den//(v-den))if v>den else h)
 E=[];r=[];T=[];t=[]
 for shift,v in [(0,q),(6,p)]:
  for a,b in v.items():E.append([int((m>>shift)&63==a)for m in K]);r.append(b)
 for a,b in product(range(6),range(6,12)):
  E.append([(m>>a)&(m>>b)&1 for m in K]);r.append(U[a][b])
 for a,b,c in combinations(range(12),3):
  h=min(U[a][b],U[a][c],U[b][c]);w=[m>>a&m>>b&m>>c&1 for m in K];T.append(w);t.append(1 if h==1 else 4)
  if h==8:T.append([-v for v in w]);t.append(-3)
 A=E+[[-v for v in x]for x in E]+T;rhs=r+[-h for h in r]+t
 return K,cap,A,rhs
def cut(K,a,d,reduced):
 I=[j for j in range(12)if a!=j];assert type(a)==int and 0<=a<12 and len(d)==len(I)and all(type(x)==int for x in d)
 h=sum(d[i]*d[j]*(27*H[ii][jj]+H[a][ii]*H[a][jj]+18*(U[a][ii]+U[a][jj])-88)for i,ii in enumerate(I)for j,jj in enumerate(I))
 row=[81*(m>>a&1)*sum(x*(m>>j&1)for j,x in zip(I,d))**2 for m in K]
 if reduced:
  g=gcd(abs(h),*row)or 1;h//=g;row=[v//g for v in row]
 return row,h
def check(z,A,h,lo,hi,st,level=0):
 if len(z)==2:
  w,g=z;assert w and all(type(j)==type(a)==int and 0<=j<len(A)and a>0 for j,a in w)
  c=[0]*len(lo);r=0
  for j,a in w:
   r+=a*h[j]
   for i,v in enumerate(A[j]):c[i]+=a*v
  gap=sum(v*(l if v>=0 else u)for v,l,u in zip(c,lo,hi))-r;assert type(g)==int and gap==g>0
  st[0]+=1;st[1]+=len(w);st[2]=min(st[2],g);st[3]=max(st[3],level);return
 assert len(z)==4;i,k,a,b=z;assert type(i)==type(k)==int and 0<=i<len(lo) and lo[i]<=k<hi[i];l=lo.copy();u=hi.copy();u[i]=k;l[i]=k+1;check(a,A,h,lo,u,st,level+1);check(b,A,h,l,hi,st,level+1)
def main():
 p={}
 for f in sorted(D.glob('prices-*.json')):
  b=json.loads(f.read_text());assert set(b).isdisjoint(p);p.update(b)
 assert set(p)=={f'{i}:{j}'for i in range(7)for j in range(i,7)}
 st=[0,0,10**30,0];cols=0;nd=0;nc=0
 for i in range(7):
  for j in range(i,7):
   reduced,C,z=p[f'{i}:{j}'];K,hi,A,h=source(i,j);cols+=len(K);nd+=len(z)==2;nc+=len(C)
   assert reduced in (0,1)
   for k,d in C:r,v=cut(K,k,d,reduced);A.append(r);h.append(v)
   check(z,A,h,[0]*len(K),hi,st)
 print('PASS 49 ordered six-word populations / 28 up to swapping words:',nd,'direct charts;',cols,'columns,',nc,'used whole-anchor directions,',st[0],'strict leaves,',st[1],'terms, min gap',st[2],', max depth',st[3])
if __name__=='__main__':main()
