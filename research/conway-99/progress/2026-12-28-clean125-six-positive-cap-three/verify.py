from itertools import product,permutations,combinations,combinations_with_replacement
from math import comb
from collections import Counter
from pathlib import Path
import json
def graphs(m):
 pairs=list(combinations(range(m),2));pp=[tuple(pairs.index(tuple(sorted((p[i],p[j]))))for i,j in pairs)for p in permutations(range(m))];seen=set();out=[]
 for mask in range(1<<len(pairs)):
  if mask in seen:continue
  orb={sum(((mask>>i)&1)<<j for i,j in enumerate(p))for p in pp};seen|=orb
  G=[0]*m
  for k,(i,j)in enumerate(pairs):
   if mask>>k&1:G[i]|=1<<j;G[j]|=1<<i
  if all((G[i]&G[j]).bit_count()<=2-(G[i]>>j&1) for i,j in pairs):out.append(G)
 return out
def build(G):
 m=len(G);ij=list(combinations(range(m),2));jj=list((i,j)for i in range(m)for j in range(m));data=[]
 for h in range(4):
  for g in range(1<<m):
   if h==3 and g:continue
   if any((g&gi).bit_count()>2-(g>>i&1)for i,gi in enumerate(G)):continue
   if any((g>>i)&(g>>j)&1 and (G[i]&G[j]).bit_count()>=2-(G[i]>>j&1)for i,j in ij):continue
   for n in range(1<<m):
    if (h==0 and n)or(h==1 and n&~g):continue
    data.append((h,g,n))
 A=[];r=[];B=[];v=[];req=[]
 def eq(fun,val):A.append([fun(*q)for q in data]);r.append(val)
 def ub(fun,val):B.append([fun(*q)for q in data]);v.append(val)
 eq(lambda h,g,n:1,93-m);eq(lambda h,g,n:h,84);eq(lambda h,g,n:comb(h,2),30)
 for i in range(m):
  eq(lambda h,g,n:g>>i&1,14-G[i].bit_count())
  eq(lambda h,g,n:(g>>i&1)*h,12)
  eq(lambda h,g,n:n>>i&1,18)
  eq(lambda h,g,n:(n>>i&1)*h,36)
  ub(lambda h,g,n:-(n>>i&1)*(h==3),-3)
  eq(lambda h,g,n:(n>>i&1)*(h+(g>>i&1)==3),6)
 for i,j in ij:
  eq(lambda h,g,n:(g>>i)&(g>>j)&1,2-(G[i]>>j&1)-(G[i]&G[j]).bit_count())
 for i,j in jj:
  eq(lambda h,g,n:(g>>i)&(n>>j)&1,6 if i==j else 2+(G[i]>>j&1))
  if i!=j:
   ed=G[i]>>j&1;q,t=(5,3)if ed else(2,1)
   ub(lambda h,g,n:q*((g>>i)&(~n>>i)&(n>>j)&1)+t*((n>>i)&(n>>j)&1),9*t)
 return data,A,r,B,v


pair=list(combinations(range(4),2))
def oc(G,L,cs):
 d=15
 pset=[p for p in permutations(range(4)) if all((G[i]>>j)&1==(G[p[i]]>>p[j])&1 and (not cs or cs[t]==cs[pair.index(tuple(sorted((p[i],p[j]))))])for t,(i,j)in enumerate(pair))]
 ans=set()
 for code in product(range(L+1),repeat=4):
  M=tuple(sorted(sum(1<<i for i,a in enumerate(code)if a==j)for j in range(L)))
  if L==3 and any(M):continue
  if L==4 and L in code and sum(x!=0 for x in M)>2:continue
  if any(tuple(sorted(sum(1<<p[i]for i in range(4)if x>>i&1)for x in M))<M for p in pset):continue
  ans.add(M)
 return sorted(ans)

def sparse(ls):return [{i:int(q)for i,q in enumerate(r)if q}for r in ls]
def basic(G,M,cs):
 dat,A,b,B,v=build(G);idx=[];ex=next((p for p,y in zip(pair,cs)if y<7),None) if cs else None
 freq=Counter(15^x for x in M)
 for k,(h,g,n)in enumerate(dat):
  if n and g&~n and any(tuple(sorted((i,j)))!=ex for i in range(4)if n>>i&1 for j in range(4)if g>>j&~(n>>j)&1):continue
  if h==3 and n not in freq:continue
  if ex is None and h==2 and g and n and n!=g and (n^g)not in M:continue
  idx.append(k)
 A=[[x[i]for i in idx]for x in A];B=[[x[i]for i in idx]for x in B];dat=[dat[i]for i in idx]
 for u,z in freq.items():A.append([int(h==3 and n==u)for h,g,n in dat]);b.append(z)
 for t,(i,j)in enumerate(pair):
  c=[(n>>i)&(n>>j)&1 for h,g,n in dat]
  if cs:A.append(c);b.append(cs[t])
  else:B.append([-u for u in c]);v.append(-7)
 return sparse(A),b,sparse(B),v,len(dat)
def rootrows(G):
 dat,A,b,B,v=build(G);dg=sum(u.bit_count()for u in G)//2;N=len(dat)
 for n,f,r in [('height',lambda h,g,n:-int(h==3),-5),('debt',lambda h,g,n:comb(n.bit_count(),2),[51,52,54][dg]-1)]:
  yield n,(sparse(A),b,sparse(B+[[f(*t)for t in dat]]),v+[r],N)
def flow(G,M,cs,fix=None):
 assert min(cs)>=7 and G==[0]*4 
 base,A,b,B,v=build(G);freq=Counter(15^mm for mm in M);idx=[]
 for k,(h,g,n)in enumerate(base):
  if n and g&~n:continue
  if h==3 and n not in freq:continue
  if h==2 and g and n and n!=g and n^g not in M:continue
  if fix and h==2 and fix.get((g,n),0)==0:continue
  idx.append(k)
 dat=[base[i]for i in idx];N=len(dat)
 aa=sparse([[r[i]for i in idx]for r in A]);bb=sparse([[r[i]for i in idx]for r in B]);r=list(b);u=list(v)
 def row(vv,terms,ineq=False):
  w={}
  for j,x in terms:
   if x:w[j]=w.get(j,0)+int(x)
  (bb if ineq else aa).append(w);(u if ineq else r).append(vv)
 for mask,nn in freq.items():row(nn,((k,1)for k,(h,g,n)in enumerate(dat)if h==3 and n==mask))
 for i,j in pair:row(-7,((k,-1)for k,(h,g,n)in enumerate(dat)if n>>i&n>>j&1),1)
 if fix:
  for ty,z in fix.items():row(z,((k,1)for k,(h,g,n)in enumerate(dat)if h==2 and (g,n)==ty))
 for (i,j),c in zip(pair,cs):row(c,((k,1)for k,(h,g,n)in enumerate(dat)if n>>i&n>>j&1))
 stars=[[]for k in dat];E=[]
 for k,(h,g,n)in enumerate(dat):
  for l in range(k,N):
   H,Gg,nn=dat[l];common=n&nn
   if (g&Gg).bit_count()>1:continue
   if any(not(n>>i&1)and H+(Gg>>i&1)-2*(nn>>i&1)>10-3*(h+(g>>i&1)) or not(nn>>i&1)and h+(g>>i&1)-2*(n>>i&1)>10-3*(H+(Gg>>i&1))for i in range(4)):continue
   if common:
    if n|nn!=15 or min(h,H)<2 or h+H==4 or common&g&Gg:continue
    if any(h+(g>>i&1)!=3 or H+(Gg>>i&1)!=3 for i in range(4)if common>>i&1):continue
   col=N+len(E);E.append((k,l));stars[k].append((l,col,1+int(l==k)))
   if k!=l:stars[l].append((k,col,1))
 for k,(h,g,n)in enumerate(dat):
  for t,f in [(14-h-g.bit_count(),lambda H,Gg,nn:1),(12-h,lambda H,Gg,nn:H)]+[(2-(g>>i&1),lambda H,Gg,nn,i=i:Gg>>i&1)for i in range(4)]+[(h+(g>>i&1)+2-4*(n>>i&1),lambda H,Gg,nn,i=i:nn>>i&1)for i in range(4)]:
   row(0,[(k,-t)]+[(col,mul*f(*dat[l]))for l,col,mul in stars[k]])
  for (i,j),c in zip(pair,cs):
   if c!=9 or ((n>>i)^(n>>j))&1:continue
   gi=(g>>i&1);ni=n>>i&1;f=[(col,mul)for l,col,mul in stars[k]if dat[l][2]>>j&~(dat[l][2]>>i)&1]
   row(0,[(k,-(2-ni-gi))]+f,1);row(0,[(k,1-ni-gi)]+[(col,-mul)for col,mul in f],1)
  for mask,mult in freq.items():row(0,[(k,-(mult-int(h==3 and n==mask)))]+[(col,mul)for l,col,mul in stars[k]if dat[l][0]==3 and dat[l][2]==mask],1)
 row(553,[(N+i,1)for i in range(len(E))]);return aa,r,bb,u,N+len(E)
def replay():
 prices=json.loads(Path(__file__).with_name('prices.json').read_text());seen=set();stats=Counter();strict=[]
 def check(name,model,typ):
  aa,b,bb,v,C=model;w=prices[name];assert name not in seen and len(set(j for j,x in w))==len(w)
  c=[0]*C;rhs=0; rows=aa+bb;tar=b+v
  for j,x in w:
   assert type(j) is int and type(x)is int and 0<=j<len(rows) and (j<len(aa)or x>=0)
   for k,t in rows[j].items():c[k]+=x*t
   rhs+=x*tar[j]
  assert rhs<0 and min(c)>=0,(name,rhs,min(c))
  seen.add(name);stats[typ]+=1;strict.append(-rhs)
 for i,G in enumerate(graphs(4)):
  if max(q.bit_count()for q in G)>1:continue
  name=str(i);d=sum(u.bit_count()for u in G)//2
  for nn,mat in rootrows(G):check(name+':'+nn,mat,'cut')
  def special(M):
   return len(M)==3 or all(x==0 for x in M)or sorted(x.bit_count() for x in M)==[0,0,0,1]or M==(1,2,4,8)
  for L in (3,4):
   for M in oc(G,L,None):
    if i==0 and special(M):continue
    key=name+':M'+','.join(map(str,M));check(key,basic(G,M,None),'any')
  if i:continue # total deficit is <=2 for nonempty G, so c>=7 throughout
  options={tuple(9-p.count(j)for j in range(6))for k in range(4)for p in combinations_with_replacement(range(6),k)}
  for cs in sorted(options):
   if any(tuple(cs[pair.index(tuple(sorted((p[i],p[j]))))]for i,j in pair)<cs for p in permutations(range(4))):continue
   for L in (3,4):
    for M in oc(G,L,cs):
     if min(cs)>=7 and (not special(M)or (L==3 and min(cs)<9)):continue
     if min(cs)==9 and M==(0,0,0,0):continue # elementary 19>18 case
     key=name+':'+''.join(map(str,cs))+':'+','.join(map(str,M))
     if key+'b' in prices:check(key+'b',basic(G,M,cs),'shape');continue
     fix=None
     if min(cs)>=7 and L==3:
      fix={(15,15):1,(3,3):1,(12,12):1,(5,5):1,(10,10):1}
      fix.update({(0,n):4-n.bit_count()for n in range(1,16)if n.bit_count()in (2,3)})
     check(key+'f',flow(G,M,cs,fix),'graph')
 assert seen==set(prices) and (len(prices),stats['graph'])==(122,5)
 assert 2*comb(3,2)+13*comb(2,2)==19>18
 print('PASS',len(prices),'strict integer certificates',dict(stats),'min strict RHS magnitude',min(strict),'; no four A000 share six positives.')
if __name__=='__main__':replay()
