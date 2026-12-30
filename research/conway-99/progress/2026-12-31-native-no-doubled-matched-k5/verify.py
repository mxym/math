from itertools import combinations,permutations,product
from pathlib import Path
from collections import Counter
import json,sys
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from gram import sch
def charts(n):
 if n==3:
  S=[[0,1,3,4],[0,2,5,6],[1,2,7,8]];ph=[[[1]*4,[1]*4,[1,t,1,1]]for t in(1,-1)]
 else:
  E=list(combinations(range(5),2));S=[[j for j,p in enumerate(E)if v in p]for v in range(5)]
  ph=[[[1 if E[j][0]==i else -1 for j in ss]for i,ss in enumerate(S)]]
 def setv(H,a,b,v):
  k=tuple(sorted((a,b)))
  if a==b or H.get(k,v)!=v:return False
  H[k]=v;return True
 for s in ph:
  H={}
  for a,p in enumerate(S):
   for i,j in combinations(range(4),2):assert setv(H,p[i],p[j],s[a][i]*s[a][j])
  U=[H]
  for a,b in combinations(range(n),2):
   p,q=S[a],S[b];z,=set(p)&set(q);i0=p.index(z);j0=q.index(z);L=[i for i in range(4)if i!=i0];R=[j for j in range(4)if j!=j0];T=[]
   for H in U:
    for pi in permutations(range(3)):
     g=H.copy()
     if all(setv(g,p[i],q[j],s[a][i]*s[b][j]*s[a][i0]*s[b][j0]*(1 if pi[ii]==jj else -1))for ii,i in enumerate(L)for jj,j in enumerate(R)):T.append(g)
   U=T
  for h in U:yield S,s,h
def core(row):
 S,s,h=row;N=2*(max(max(v)for v in S)+1)
 u=[[22 if i==j else 1 if i//2==j//2 or h[tuple(sorted((i//2,j//2)))]==(1 if (i^j)&1==0 else -1) else 8 for j in range(N)]for i in range(N)];H=[[(9*a-44)//7 for a in r]for r in u];z,d,rank=sch(H)
 Q=[];M=[];K=[0];seen=0
 for p,t in zip(S,s):
  ix=[2*v+int(a<0)for v,a in zip(p,t)]+[2*v+int(a>0)for v,a in zip(p,t)]
  trans=lambda b:sum(1<<v for i,v in enumerate(ix)if b>>i&1);q={0:17}
  for i,j in product(range(4),repeat=2):q[trans(1<<i|16<<j)]=1 if i==j else 6
  for a in range(16):
   if a.bit_count()==2:q[trans(a|16*(15^a))]=1
  m=trans(255);Q.append(q);M.append(m);K=[a|b for a in K for b in q if (a^b)&seen&m==0];seen|=m
 cols=[];cap=[]
 for b in K:
  v=z(b)
  if v is None:continue
  cols.append(b);c=min(q[b&m]for q,m in zip(Q,M));cap.append(min(c,27*d//(v-d))if v>d else c)
 E=[];w=[]
 for q,m in zip(Q,M):
  for a,c in q.items():E.append((m,a,1,c))
 for i,j in combinations(range(N),2):
  m=1<<i|1<<j
  if not any(k&m==m for k in M):E.append((m,m,1,u[i][j]))
 R=E+[(m,a,-1,-c)for m,a,_,c in E]
 for i,j,k in combinations(range(N),3):
  m=1<<i|1<<j|1<<k;h0=min(u[i][j],u[i][k],u[j][k]);R.append((m,m,1,1 if h0==1 else 4))
  if h0==8:R.append((m,m,-1,-3))
 return H,u,rank,cols,cap,R
def price(H,U,K,cap,R,p):
 N=len(H);C,w,g=p;v=[0]*len(K);r=0
 for j,a in w:
  assert type(j)==type(a)==int and j>=0 and a>0
  if j<len(R):
   m,p,s,h=R[j];r+=a*h
   for z,b in enumerate(K):v[z]+=a*s*((b&m)==p)
  else:
   k,d=C[j-len(R)];I=[i for i in range(N)if i!=k];assert 0<=k<N and len(d)==N-1 and all(type(z)==int for z in d)
   r+=a*sum(d[i]*d[j]*(27*H[ii][jj]+H[k][ii]*H[k][jj]+18*(U[k][ii]+U[k][jj])-88)for i,ii in enumerate(I)for j,jj in enumerate(I))
   for t,b in enumerate(K):
    if b>>k&1:v[t]+=81*a*sum(z*(b>>i&1)for i,z in zip(I,d))**2
 gap=sum(min(0,a)*b for a,b in zip(v,cap))-r;assert gap==g>0
 return len(K),len(w),gap
def main():
 P=json.loads((D/'prices.json').read_text());used=set()
 for n in (3,5):
  U=list(charts(n));assert len(U)==(16 if n==3 else 2);r=Counter();st=[]
  for i,z in enumerate(U):
   H,u,rank,col,cap,R=core(z);r[rank]+=1
   if rank<15:assert n==3 and rank==14;continue
   k=f'{n}:{i}';used.add(k);st.append(price(H,u,col,cap,R,P[k]))
  assert r==({14:4,15:12}if n==3 else {16:2})
  print('PASS',n,'stars:',len(U),'charts; actual ranks',dict(r),';',len(st),'strict prices,',sum(x for x,y,g in st),'columns,',sum(y for x,y,g in st),'terms, min gap',min(g for _,_,g in st))
 assert used==set(P)
if __name__=='__main__':main()
