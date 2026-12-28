from itertools import combinations_with_replacement, combinations
from math import comb
names=['P','N','I','p','n','i','C','M','D','X','H'];P,N,I,p,n,i,C,M,D,X,H=range(len(names))
def typ(r):
 sz=[3,3,3,4,4,12,4,8,58-14*r,4*r,10*r]
 out=[]; vals=[]
 for t in range(11):
  color= [0,1,2,0,1,2,3,3,3,3,3][t]; cp,cn,vw,br=[[0,4,0,10],[4,0,0,10],[0,0,0,14],[1,1,3,9]][color]
  for pp in range(min(cp,3)+1):
   for nn in range(min(cn,3)+1):
    for ff in range(min(vw,3)+1):
     if t in (P,N,I,D): hr=[(0,0,b,b)for b in range(5)]
     elif t in (p,n,i,C,M): hr=[(1,1,b,b)for b in range(4)]
     elif t==X: hr=[(1,0,5,0)]
     else: hr=[(2,0,b,b+2)for b in range(3)]
     for a,ao,b,bo in hr:
      A=a+(r-1)*ao;B=b+(r-1)*bo
      yy1=(t in (X,P))-(t in (H,C,n));yy2=(t in (X,N))-(t in (H,C,p));yy3=(t in (X,I))-(t in (H,M))
      cc=a+pp-b-(cn-nn)+4*yy1+2
      if cc!=a+nn-b-(cp-pp)+4*yy2+2:continue
      mm=a+ff-b+4*yy3+2
      dd=br-A-B-cc-mm
      row=[pp,nn,ff,cp-pp,cn-nn,vw-ff,cc,mm,dd,A,B]
      if min(row)<0 or any(xx>u-(k==t)for k,(xx,u)in enumerate(zip(row,sz))):continue
      if sum(row)!=14:continue
      # if C then actual common L is negative isolate => no B2 neighbors.
      if t==C and b:continue
      # Each X has precisely 1 common L,2 M,3 blank i,each sign 1 in p/n.
      if t==X and (pp or nn or ff or cc!=1 or mm!=2 or dd):continue
      # B0 layer private triple is Xblind, sees at most two H.
      if t in (P,N,I) and b>2:continue
      # B2 is always negative for its label, degree <=2 there.
      if t==H and b>2:continue
      # Within the Fano positive and negative tails, 7 shore sets are independent; Fano cell cols above.
      # Neighbor count in entire B1 recovers H_i-degree.
      u1=sum(row[j]for j in(p,n,i,C,M))
      if u1 != (8 if t==X else 8-2*a-2*b):continue
      key=(t,b,pp,nn,ff)
      vals.append(key);out.append(row)
 return sz,vals,out
def mat(r,get=False):
 s,v,A=typ(r)
 rows=[];rhs=[];K=len(s)
 for k in range(K):
  rows.append([int(t==k)for t,*_ in v]);rhs.append(s[k])
 for k,j in combinations(range(K),2):
  rows.append([a[j]*(t==k)-a[k]*(t==j)for (t,*_),a in zip(v,A)]);rhs.append(0)
 for k,j in combinations_with_replacement(range(K),2):
  rows.append([a[k]*(a[j]-(k==j))+a[j]*(t==k) for (t,*_),a in zip(v,A)]);rhs.append(2*s[k]*(s[j]-(k==j)))
 return s,v,A,rows,rhs

def refine(r,zs,cols):
 ans=[]
 for (t,b,pp,nn,ff),v in zip(zs,cols):
  a=1 if t in(p,n,i,C,M,X) else 2 if t==H else 0
  ao=0 if t in(X,H)else a
  zvec=[]
  for P0,L1,s in [(P,n,pp),(N,p,nn),(I,M,ff)]:
   cases=[(a,(t in(X,P0))-(t in (H,C,L1) if P0!=I else t in(H,M)))]
   if r>1:cases+= [(ao,(t==P0) -(t in (C,L1)if P0!=I else t==M))]*(r-1)
   count=0
   for h,y in cases:
    deg=h+s
    if (y==0 and deg>2)or(y==-1 and deg not in(2,3,4))or(y==1 and deg!=int(t==X)):
     count=None;break
    count+=int((y==0 and deg==2)or(y==-1 and deg==4))
   zvec.append(count)
  ans.append(zvec if all(v is not None for v in zvec)else None)
 return ans

ss,ps,cc,rows,bb=mat(2);zz=refine(2,ps,cc);ix=[k for k,q in enumerate(zz) if q is not None]
cpat=[ps[k] for k in ix];cval=[cc[k] for k in ix]
abase=[[row[k] for k in ix] for row in rows]+[[zz[k][j] for k in ix] for j in range(3)]
br=bb+[4,4,4]
from itertools import combinations,permutations,product,permutations
from collections import Counter,defaultdict
from math import comb
S=range(1,8)
def dot(p,l):return (p&l).bit_count()&1
def lm(p,z):return p[z-1]
def aids():
 out=[]
 for a,b,c in permutations(S,3):
  if a^b==c:continue
  F=tuple((a if j&1 else 0)^(b if j&2 else 0)^(c if j&4 else 0)for j in S)
  G=tuple(next(z for z in S if all(dot(F[j-1],z)==dot(j,h)for j in S))for h in S)
  out.append((F,G))
 return out
def fkey(tup):
 p,n=tup;return tuple(p),tuple(n)
def ft(a,g):
 p,n=g;return tuple(sorted(lm(a[0],x)for x in p)),tuple(sorted(lm(a[1],x)for x in n))
def fcan():
 dic={};A=aids()
 for p in combinations(S,3):
  for n in combinations(S,3):
   if (p,n) in dic:continue
   oo={ft(a,z)for a in A for z in [(p,n),(n,p)]}
   for t in oo:dic[t]=min(oo)
 return sorted(set(dic.values()))

def ids(m):
 while m:x=m&-m;yield x.bit_length()-1;m-=x
def check(board,full=1,get=False):
 f=board;A=[sum(1<<(7+y)for y in range(7)if dot(x+1,y+1))for x in range(7)]+[sum(1<<x for x in range(7)if dot(x+1,y+1))for y in range(7)]
 N0=len(A); ALL=(1<<14)-1; pp,nn=f
 tcore=[P if s in pp else p for s in range(1,8)]+[N if s in nn else n for s in range(1,8)]
 maskby=[sum(1<<i for i,t in enumerate(tcore)if t==j)for j in range(11)]
 csets=[P,N,p,n] # complete named classes
 extcat=[I,i,C,M,D,X,H]
 # pair deficits
 pairs=list(combinations(range(14),2));pair_id={t:k for k,t in enumerate(pairs)}
 rhs=[2-(A[u]>>v&1)-(A[u]&A[v]).bit_count()for u,v in pairs]
 cols=[];k0=len(rhs);rhs += [1]*14
 ke=len(rhs);rhs +=[0]*(len(extcat)*14)
 ka=len(rhs);rhs+=list(br)
 # sparse rows recognized for aggregate type
 idrows=[[(ka+j,int(abase[j][it]))for j in (j for j in range(len(abase)) if abase[j][it])]for it in range(len(cval))]
 def matching(t,m):
  vals=[(m&maskby[j]).bit_count()for j in csets]
  return [a for a,((tt,*_),xx)in enumerate(zip(cpat,cval))if tt==t and all(xx[j]==w for j,w in zip(csets,vals))]
 def addC(t,m,ondeck):
  types=matching(t,m)
  if not types:return
  u=list(ids(m))
  if ondeck is None:
   if any((A[j]&m).bit_count()>2-int(j in u)for j in range(14)):return
   ij=[pair_id[x]for x in combinations(u,2)]
   if any(rhs[j]==0 for j in ij):return
   common=[(j,1)for j in ij]+[(ke+x*len(extcat)+extcat.index(t),1)for x in u]
  else:common=[(k0+ondeck,1)]
  for it in types:
   qmy=common
   if ondeck is not None:
    qmy=common+[(ke+ondeck*len(extcat)+k,-cval[it][t1])for k,t1 in enumerate(extcat)if cval[it][t1]]
   cols.append(qmy+idrows[it])
 for u,t in enumerate(tcore):
  if not matching(t,A[u]):
   return None
  addC(t,A[u],u)
 fpm=[(1<<x)|(1<<(7+y))for x in range(7)for y in range(7)]
 for t in extcat:
  fbits=[0]if t in (I,i)else fpm
  for fs in fbits:addC(t,fs,None)
 if not cols:return None
 return cols,rhs
def verify():
 import json
 from pathlib import Path
 ctr=Counter();gl=aids();allpairs=set();assert len(gl)==168
 for f in fcan():
  orbit={ft(a,z)for a in gl for z in [f,f[::-1]]}
  assert min(orbit)==f and not(allpairs & orbit);allpairs.update(orbit)
 assert len(allpairs)==1225
 prices=json.loads(Path(__file__).with_name('prices.json').read_text())
 remain=[]
 for f in fcan():
  board=check(f)
  if board is None: ctr['named class absent']+=1;continue
  d,b=board; pp=prices.get(str(f))
  if pp is None:remain.append(f);continue
  v={int(k):u for k,u in pp.items()}
  lo=min(sum(v.get(k,0)*x for k,x in cc)for cc in d);rhs=sum(v[k]*b[k]for k in v)
  assert lo>=0>rhs
  print('orbit',f,'columns',len(d),'margin',rhs);ctr['integer contradiction']+=1
 assert remain==[((1,2,3),(1,4,5))] and ctr=={'named class absent':6,'integer contradiction':4}
 pp,nn=remain[0];a=[[dot(x,y)for y in nn]for x in pp]
 assert a==[[1,0,1],[0,0,0],[1,0,1]]
 assert 2*21-2-(18+2*10)==2
 print('PASS 1225 configurations, 11 orbits, ten impossible; final four Fano edges form a square.')
if __name__=='__main__':verify()
