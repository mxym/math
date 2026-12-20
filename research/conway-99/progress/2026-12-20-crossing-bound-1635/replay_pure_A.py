"""Integer-only replay for all transfers with >=2 whole defect pairs at the unique h=2 chart."""
from collections import defaultdict,Counter
from itertools import product,combinations,permutations
from functools import lru_cache
from pathlib import Path
import json
A_CODE=182715067048
E=list(combinations(range(7),2));ES={p:i for i,p in enumerate(E)}
def edge(i,j):return ES[tuple(sorted((i,j)))]
@lru_cache(None)
def chart(code):
 M=[(1<<i)|(1<<j)for i,j in E];arc=set();g=[set()for _ in range(7)];tail=[-1]*21;head=[-1]*21
 par=list(range(14));trees=[[]for _ in range(14)];ch=[]
 def root(x):
  while par[x]!=x:x=par[x]
  return x
 for j in range(1,7):
  for i in range(j):
   a=(code>>(j*(j-1)+2*i))&3;e=edge(i,j)
   if not a:g[i].add(j);g[j].add(i);continue
   x,y=(i,j)if a==1 else(j,i);arc.add((x,y));y+=7;tail[e]=x;head[e]=y
   u,v=root(x),root(y)
   if u==v:ch.append(e)
   else:par[u]=v;trees[x].append((y,e));trees[y].append((x,e))
 k=len(ch);rest=[j for j in range(21)if j not in ch];F=[[0]*k for _ in E]
 for i,e in enumerate(ch):
  x,y=tail[e],head[e];pa={x:(x,-1)};B=[x]
  for p in B:
   for q,b in trees[p]:
    if q not in pa:pa[q]=(p,b);B.append(q)
  F[e][i]=1;sg=-1
  while y!=x:y,b=pa[y];F[b][i]=sg;sg=-sg
 tri,=[s for s in combinations(range(7),3)if all(g[j]==set(s)-{j} for j in s)]
 ax=[j for j in range(7)if j not in tri]+list(tri[:2]);T=tri[2];assert all((i,j)in arc for i in tri for j in ax[:4])
 tar=[edge(T,i)for i in ax];states=defaultdict(list)
 for z in product((-1,0,1),repeat=k):
  w=[sum(u*v for u,v in zip(z,f))for f in F]
  if max(map(abs,w))>1:continue
  for h in range(21):
   if w[h]!=-(tail[h]>=0):continue
   if any(j!=h and M[j]&M[h] and w[j]!=0 and(w[j]<0 or(tail[j]!=tail[h]and head[j]!=head[h]))for j in range(21)):continue
   d=tuple(2*(h==j)+int(not(M[j]&M[h]))+w[j]for j in range(21))
   mate=tuple(2*(h==j)+(w[j]if head[j]==head[h]else 0)for j in range(21))
   states[h,tuple(d[j]for j in tar)].append((h,z,d,mate))
 return k,ch,rest,F,ax,tar,states,arc
def verify(J):
 code=J['code'];assert code==A_CODE
 k,ch,rest,F,ax,tar,dom,arc=chart(code);mu=[0]*(21+21*k);lm=[0]*105
 for j,v in J['mu']:mu[j]=v
 for j,v in J['lambda']:lm[j]=v
 assert max(lm)<=0
 sh={tuple(tuple(z)if isinstance(z,list)else z for z in key):v for key,v in J['shell']}
 scale=J['scale'];m=J['matrix'];mat=[list(r)+[0,0]for r in m]+[[0,0,0,0,2,0],[0,0,0,0,0,2]]
 assert all(sum(r)==2 for r in mat)and all(sum(r[i]for r in mat)==2 for i in range(6))and all(mat[i][i]==0 for i in range(4))
 C=[{i}for i in range(6)]
 for i,j in product(range(6),repeat=2):
  if not mat[i][j]:continue
  a=next(s for s in C if i in s);b=next(s for s in C if j in s)
  if a!=b:C.remove(b);a.update(b)
 tests=[(a,b)for b in range(21)for a in range(b)if not set(E[a])&set(E[b])];assert len(tests)==105
 @lru_cache(None)
 def pay(s):
  h,z,d,ma=s;b=mu[h]
  for a in range(k):
   i0=21+a*len(rest)
   if h in ch:
    b-=z[a]*sum(mu[i0+j]*F[e][ch.index(h)]for j,e in enumerate(rest))
   else:b+=z[a]*mu[i0+rest.index(h)]
   j0=21+k*len(rest)+a*k
   b+=(z[a]+7*(h==ch[a]))*sum(mu[j0+j]*z[j]for j in range(k))
  return b-sum(w*((ma[i]+(h==i))*d[j]+ma[j]*d[i])for (i,j),w in zip(tests,lm)if w)
 def rr(key):
  return sh.get(key,0)
 def residual(s,t,i,j):
  I=2*(i==j)
  if (s,t)==(0,1):edge,path=I,mat[j][i]
  elif(s,t)==(0,2):edge,path=I,mat[i][j]
  else:edge,path=mat[i][j],I
  return 8-3*edge-path
 L=4*sum(mu[:21])-16*sum(lm)
 for key,c in sh.items():
  if key[0]=='near':_,s,a,d=key;L+=c*(mat[a][d]if s==1 else mat[d][a])
  elif key[0]=='one':L+=4*c
  elif key[0]=='two':L+=c*residual(*key[1:])
  else:assert key[0]=='ties'
 correction=0
 def clipped(dualcolumn):return min(0,-dualcolumn)
 for a,b in product(range(6),repeat=2):
  if not mat[a][b]:continue
  for s,f,o in ((1,a,b),(2,b,a)):
   gr=('near',s,f,o);p=tuple((j==f)+(j==o)for j in range(6))
   for typ in dom[tar[f],p]:correction+=clipped(pay(typ)+rr(gr))
 combs=list(combinations(range(6),2));kept=set()
 for x,y,z in product(combs,repeat=3):
  cnt=Counter(x+y+z)
  if any(sum(cnt[t]for t in S)!=len(S)for S in C):continue
  ct=Counter(y+z);p=tuple(ct[i]for i in range(6));h=edge(ax[x[0]],ax[x[1]])
  if not dom[h,p]:continue
  gr=('ties',h,p);kept.add((h,p));s=-rr(gr);vv=(x,y,z)
  s+=sum(rr(('one',i,*pp))for i,pp in enumerate(vv))
  s+=sum(rr(('two',a,b,i,j))for a,b in combinations(range(3),2)for i,j in product(vv[a],vv[b]))
  correction+=clipped(s)
 for h,p in kept:
  for typ in dom[h,p]:correction+=clipped(pay(typ)+rr(('ties',h,p)))
 correction+=sum(min(0,scale+x)for x in lm)
 L+=60*correction
 assert L==J['numerator']and L>(J['target']-1)*scale
 return L,scale
def main():
 cert=[json.loads(l)for l in Path('marked_pure_A.jsonl').read_text().splitlines()];assert len(cert)==7
 _,_,_,_,ax,_,_,arc=chart(A_CODE);group=[]
 for u in permutations(range(4)):
  p=dict(zip(ax[:4],[ax[j]for j in u]));p.update({t:t for t in set(range(7))-set(ax[:4])})
  if all((p[i],p[j])in arc for i,j in arc):group.append(u)
 opt=[r for r in product(range(3),repeat=4)if sum(r)==2]
 universe=set()
 for m in product(*[[r for r in opt if not r[i]]for i in range(4)]):
  if all(sum(r[i]for r in m)==2 for i in range(4)):universe.add(m)
 assert len(universe)==42
 need={m for m in universe if sum(2 in r for r in m)>=2};proved=set()
 for rec in cert:
  L,s=verify(rec);m=rec['matrix'];print('transfer',m,'h >=',rec['target'],'numerator/scale',L,s)
  assert rec['target']>=3
  for U in [m,tuple(zip(*m))]:
   for p in group:proved.add(tuple(tuple(U[p[i]][p[j]]for j in range(4))for i in range(4)))
 assert proved==need
 print('Exactly',len(proved),'of 42 matrices have >=2 whole-pair transfers; excluded at h=2.')
if __name__=='__main__':main()
