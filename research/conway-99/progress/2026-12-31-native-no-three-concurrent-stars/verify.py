from itertools import permutations,product,combinations
from pathlib import Path
from collections import Counter
import json,gzip,base64
D=Path(__file__).resolve().parent
perm=list(permutations(range(4)));swap=[(0,1,2,3),(0,1,3,2)]
ty=[p for p in perm if p[0]!=0 and p[1]!=1 and p==min(tuple(v[p[u[i]]] for i in range(4))for u,v in product(swap,repeat=2))]
def inst(F,tw):
 ed=list(combinations(range(3),2));P=[];Q=[];G=[[0]*18 for i in range(18)]
 for i in range(3):
  f=[];s=[]
  for e in ed:
   if i not in e:continue
   k=ed.index(e);a=0 if i==e[0]else 1^(int(k==2)&tw);f.append(2*k+a);s.append(2*k+1-a)
  f.extend([6+4*i,7+4*i]);s.extend([8+4*i,9+4*i]);P.append(sum(1<<x for x in f+s));q={0:14}
  for a,b in product(range(4),repeat=2):
   if F[i][a]!=b:q[(1<<f[a])|(1<<s[b])]=7-int(a==b and a<2)
  Q.append(q)
  for a,b in combinations(f+s,2):
   if (a in f)==(b in f):vv=1
   else:
    x,y=(a,b)if a in f else(b,a);vv=1 if F[i][f.index(x)]==s.index(y)else 8
   assert G[a][b]in(0,vv);G[a][b]=G[b][a]=vv
 K=list(dict.fromkeys(a|b|c for a,b,c in product(*Q)if (a^b)&P[0]&P[1]==0 and (a^c)&P[0]&P[2]==0 and (b^c)&P[1]&P[2]==0));n=len(K)
 rows=[];pairs=[]
 def add(S,h,d,x):rows.append((S,h,d));return len(rows)-1
 eq=[(list(range(n)),96)]
 for m,q in zip(P,Q):
  for b,h in q.items():eq.append(([i for i,k in enumerate(K)if k&m==b],h))
 for i,j in ed:eq.append(([l for l,k in enumerate(K)if not(k&P[i])and not(k&P[j])],2))
 for v in(1,-1):rows.extend((S,v,v*h)for S,h in eq)
 for a,b in combinations(range(18),2):
  if G[a][b]:continue
  S=[l for l,k in enumerate(K)if k>>a&k>>b&1];z=sum(x>>a&x>>b&1 for x in P);pairs.append((S,1-z));rows.extend([(S,1,8-z),(S,-1,z-1)])
 ub=[]
 for k in K:
  w=[i for i in range(18)if k>>i&1];h=4 if len(w)>=3 else 7 if w else 2;ub.append(1 if any(G[a][b]==1 for a,b in combinations(w,2))else h)
 return n,rows,pairs,ub
def check(z,R,P,lb,ub,st,level=0):
 if isinstance(z[0],list):
  w,g=z;assert len(w)>0 and all(type(j)==type(a)==int and a>0 and 0<=j<len(R) for j,a in w)
  c=[0]*len(lb);h=0
  for j,a in w:
   I,s,b=R[j];h+=a*b
   for i in I:c[i]+=a*s
  gap=sum(v*(l if v>=0 else u)for v,l,u in zip(c,lb,ub))-h
  assert gap==g>0
  st[0]+=1;st[1]+=len(w);st[2]=min(st[2],g);st[3]=max(st[3],level);return
 j=z[0];assert type(j)==int
 if j>=0:
  assert len(z)==3 and j<len(P);I,b=P[j]
  check(z[1],R+[(I,1,b)],P,lb,ub,st,level+1);check(z[2],R+[(I,-1,-b-7)],P,lb,ub,st,level+1)
 else:
  j=-1-j;k=z[1];assert len(z)==4 and 0<=j<len(lb)and type(k)==int and lb[j]<=k<ub[j]
  lo=lb.copy();hi=ub.copy();hi[j]=k;lo[j]=k+1
  check(z[2],R,P,lb,hi,st,level+1);check(z[3],R,P,lo,ub,st,level+1)
def main():
 shards=sorted(D.glob('cert-*.b64'));d=json.loads(gzip.decompress(b''.join(base64.b64decode(s.read_bytes(),validate=True)for s in shards)))
 assert set(d)=={str(i)for i in range(128)} and len(ty)==4
 st=[0,0,10**30,0];p=0;cols=0
 for i,(f,t)in enumerate(product(product(ty,repeat=3),range(2))):
  n,r,Q,ub=inst(f,t);cols+=n;z=d[str(i)];p+=isinstance(z[0],list);check(z,r,Q,[0]*n,ub,st)
 print('PASS 128 orientation charts,',p,'direct prices;',cols,'station columns;',st[0],'strict leaves,',st[1],'positive terms, minimum gap',st[2],', deepest branch',st[3])
if __name__=='__main__':main()
