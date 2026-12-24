import itertools as I, collections as C
def banks(mat):
 n=len(mat);out=set();cnt=0
 for U in I.combinations(range(n),3):
  for V in I.combinations(range(n),3):
   if sum(mat[i][j]for i in U for j in V)!=7:continue
   if any(sum(mat[i][j] for j in V)>1 for i in range(n)if i not in U) and n==8:continue
   if any(sum(mat[i][j] for i in U)>1 for j in range(n)if j not in V) and n==8:continue
   cnt+=1
   for us in I.permutations(U):
    for vs in I.permutations(V):
     if any(mat[i][j]!=(int(k!=l or k==0))for k,i in enumerate(us)for l,j in enumerate(vs)):continue
     def choices(base,cls):
      cats=C.defaultdict(list)
      for t in range(n):
       if t not in base:cats[tuple(cls(t))].append(t)
      return [tuple(x for ar in c for x in ar)for c in I.product(*[I.permutations(cats[k])for k in sorted(cats)])]
     ups=choices(U,lambda i:(mat[i][j]for j in vs));vps=choices(V,lambda j:(mat[i][j]for i in us))
     best=min(tuple(sum(mat[i][j]<<k for k,j in enumerate(vs+vk))for i in us+uk)for uk in ups for vk in vps);out.add(best)
 return sorted(out),cnt
CS=[53,77,83,106,154,166,169,212]
fmat=[[w>>j&1 for j in range(8)]for w in CS]
hmat=[[int((j-i)%7 not in (0,1,3))for j in range(7)]for i in range(7)]
bb,cb=banks(fmat);cc,ch=banks(hmat)
print('families',cb,ch,len(bb),len(cc),flush=True)
def vis(ww,side):
 return [sum((ww[k]>>j)&1 for k in range(3)) for j in range(3,len(ww))]if side else [(m&7).bit_count()for m in ww[3:]]
def adj(R,i,j):
 R[i]|=1<<j;R[j]|=1<<i
def join(f,h):
 # order f+ 0..7, f- 8..15. h common +0..2, -8..10, private +16..19, -20..23.
 P=[0,1,2,16,17,18,19];N=[8,9,10,20,21,22,23]
 r=[0]*24
 for i in range(8):
  for j in range(8):
   if f[i]>>j&1:adj(r,i,j+8)
 for i in range(7):
  for j in range(7):
   if h[i]>>j&1:adj(r,P[i],N[j])
 av=[]
 for side in range(2):
  deg=vis(h,side);assert sorted(deg)==[1,1,1,2]
  ar=tuple(i for i,c in enumerate(deg)for _ in range(c));av.append(sorted(set(I.permutations(ar))))
 for a in av[0]:
  ra=r[:]
  for i,j in enumerate(a):adj(ra,i+3,j+16)
  for b in av[1]:
   rb=ra[:]
   for i,j in enumerate(b):adj(rb,i+11,j+20)
   if any((rb[p]&rb[q]).bit_count()>2-(rb[p]>>q&1)for p in range(24)for q in range(p)):continue
   yield rb
# Exact external mask generation
from functools import lru_cache
@lru_cache(None)
def masks():
 P=(0,1,2,16,17,18,19);N=(8,9,10,20,21,22,23)
 def co(rr,k):return [sum(1<<a for a in u)for u in I.combinations(rr,k)]
 out=set()
 for n in range(3):
  for z,w in I.product(co(range(8),n),co(range(8,16),n)):
   q=z|w;k=(z&7).bit_count();j=((w>>8)&7).bit_count()
   for ht in range(max(k,j),2):
    for a,b in I.product(co(P[3:],ht-k),co(N[3:],ht-j)):
     out.add(q|a|b)
 return sorted(out)
def schedule(B):
 n=24;bad=[0]*24; pairs=[(i,j)for i in range(n) for j in range(i)];rhs=[75]+[14-r.bit_count()for r in B]+[2-(B[i]>>j&1)-(B[i]&B[j]).bit_count()for i,j in pairs]
 for a,(i,j)in zip(rhs[25:],pairs):
  if a==0:adj(bad,i,j)
 survive=[]
 for m in masks():
  if any(m>>i&1 and bad[i]&m for i in range(n)):continue
  if any((b&m).bit_count()>2-(m>>i&1)for i,b in enumerate(B)):continue
  survive.append(m)
 return rhs,survive
def canon(B):
 def shape(U,ref,rev):
  # sort labels of known groups by neighbor-to-named-table profile, within equal slots exhaustive
  d=C.defaultdict(list)
  for u in U:d[tuple((B[u]>>v)&1 for v in ref)].append(u)
  return [tuple(i for t in z for i in t)for z in I.product(*(I.permutations(d[k])for k in sorted(d)))]
 al=[]
 for flip in range(2):
  for sig in range(2):
   J=[0,1+flip,2-flip];L=[u+8 for u in J]
   fu=list(range(3,8));fv=list(range(11,16));hu=list(range(16,20));hv=list(range(20,24))
   if sig:J,L=L,J;fu,fv=fv,fu;hu,hv=hv,hu
   for a,b,c,d in I.product(shape(fu,L,0),shape(fv,J,0),shape(hu,L,0),shape(hv,J,0)):
    P=tuple(J+L)+a+b+c+d
    # store all adjacency bits; sufficient to prove an actual colored core relabeling
    al.append(tuple(sum((B[p]>>q&1)<<j for j,q in enumerate(P)) for p in P))
 return min(al)
def highwords(B,cap=10**12):
 h2=[j for j in range(16,24)if (B[j]&255).bit_count()==2]
 p0=[(B[j]&255)for j in h2];n0=[(B[j]&65280)for j in h2]
 rhs,ms=schedule(B)
 words=[m for m in ms if (m&255).bit_count()==2 and not any(m>>j&1 for j in h2)]
 S=C.defaultdict(list)
 for m in words:S[m&255].append(m)
 assert len(S)==6
 pz=sorted(S,key=lambda p:len(S[p])); need={(i,j):2-(B[i]>>j&1)-(B[i]&B[j]).bit_count()for i in range(24)for j in range(i)}
 inds={m:list(I.combinations([i for i in range(24)if m>>i&1],2))for m in words}
 def req(m):return all(need[y,x]>0 for x,y in inds[m])
 def dfs(ps,used,prior):
  if not ps:yield tuple(prior);return
  if any(not any(not ((m&65280) in used) and req(m) and all((t&m).bit_count()<=2 for t in prior)for m in S[v])for v in ps):return
  p=ps[0]
  for m in S[p]:
   n=m&65280
   if n in used or not req(m) or any((t&m).bit_count()>2 for t in prior):continue
   for x,y in inds[m]:need[y,x]-=1
   yield from dfs(ps[1:],used|{n},prior+[m])
   for x,y in inds[m]:need[y,x]+=1
 yield from I.islice(dfs(pz,set(),[]),cap)
def get30(B,vs):
 ret=B.copy()+[0]*6
 for i,m in enumerate(vs):
  for j in range(24):
   if m>>j&1:adj(ret,j,24+i)
 return ret
FN=7|7<<8|255<<16
def expand30(B,vs):
 A=get30(B,vs);N=len(A)
 pairs=[(i,j)for i in range(N)for j in range(i)];need=[2-(A[i]>>j&1)-(A[i]&A[j]).bit_count() for i,j in pairs]
 assert min(need)>=0
 bad=[0]*N
 for c,(i,j)in zip(need,pairs):
  if not c:adj(bad,i,j)
 hs=sum(1<<i for i in range(16,30)if (A[i]&255).bit_count()==2)
 assert hs.bit_count()==8
 bh=sum(1<<i for i in range(16,30)if not (FN>>i&1) and not(A[i]&FN))
 ms=[]
 for m in masks():
  if (m&255).bit_count()>=2:continue
  low=[i for i in range(24)if m>>i&1]
  if any(m&bad[i] for i in low):continue
  left=[i for i in range(24,30)if not(m&bad[i])]
  for k in range(1<<len(left)):
   im=[i for j,i in enumerate(left)if k>>j&1];w=m|sum(1<<i for i in im)
   if any(w&bad[i]for i in im):continue
   if not(m&FN)and w&bh:continue
   if not(m&255)and (w&hs).bit_count()<2:continue
   if any((w&r).bit_count()>2-(w>>j&1)for j,r in enumerate(A)):continue
   ms.append(w)
 rhs=[69]+[14-g.bit_count()for g in A]+need
 rows=[(1,0)]+[(1,1<<i)for i in range(N)]+[(1,(1<<i)|(1<<j))for i,j in pairs]
 for i in range(N):
  if not (FN>>i&1):
   rhs.append((3 if A[i]&FN else 0)-(A[i]&bh).bit_count());rows.append((2,1<<i))
  if i>=16:
   rhs.append((A[i]&hs).bit_count()+3*(A[i]&255).bit_count()-2);rows.append((3,1<<i))
 return rhs,rows,ms
def initial24(B):
 hs=[j for j in range(16,24)if (B[j]&255).bit_count()==2]
 rhs,ms=schedule(B);ms=[m for m in ms if (m&255).bit_count()!=2 or not any(m>>j&1 for j in hs)]
 n=24;desc=[(1,0)]+[(1,1<<i)for i in range(n)]+[(1,(1<<i)|(1<<j))for i in range(n)for j in range(i)]
 for i in [3,4,5,6,7,11,12,13,14,15]:
  desc.append((2,1<<i));rhs.append(3)
 for i in range(16):
  desc.append((4,1<<i));rhs.append(2-sum(B[i]>>j&1 for j in hs))
 for i in hs:desc.append((3,1<<i));rhs.append(4)
 return rhs,desc,ms
def descriptor(B):
 n=len(B);pairs=[(i,j)for i in range(n)for j in range(i)]
 rhs=[99-n]+[14-r.bit_count()for r in B]+[2-(B[i]>>j&1)-(B[i]&B[j]).bit_count()for i,j in pairs]
 d=[(1,0)]+[(1,1<<i)for i in range(n)]+[(1,(1<<i)|(1<<j))for i,j in pairs]
 hs=sum(1<<i for i in range(16,n)if (B[i]&255).bit_count()==2);assert hs.bit_count()==8
 fhb=sum(1<<i for i in range(n)if not(FN>>i&1)and not(B[i]&FN))
 qb=sum(1<<i for i in range(16,n)if not(B[i]&65535))
 for i in range(n):
  if not FN>>i&1:d.append((2,1<<i));rhs.append((3 if B[i]&FN else 0)-(B[i]&fhb).bit_count())
  if i>=16:d.append((3,1<<i));rhs.append((B[i]&hs).bit_count()+3*(B[i]&255).bit_count()-2-(B[i]&qb).bit_count())
 return rhs,d
def condition(t,k,w):return (w&k)==k and (t!=2 or not(w&FN))and(t!=3 or not(w&65535))and(t!=4 or(w&255).bit_count()==2)

def integer_psd(B,ms):
 n=len(B);kept=ms
 for a,b,c in [(27,-9,1),(44,11,-2)]:
  M=[[a*int(i==j)+b*((B[i]>>j)&1)+c for j in range(n)]for i in range(n)]
  V=[[b*((w>>j)&1)+c for j in range(n)]for w in kept];Z=[a+c]*len(kept);ok=[True]*len(kept);prev=1
  for i in range(n):
   d=M[i][i]
   if d<0:return []
   if not d:
    if any(M[i][j]for j in range(i+1,n)):return []
    for t,v in enumerate(V):
     if v[i]:ok[t]=False
    continue
   ii=range(i+1,n);row=M[i]
   for t,v in enumerate(V):
    if not ok[t]:continue
    k=v[i];z=d*Z[t]-k*k
    if z<0:ok[t]=False;continue
    assert z%prev==0
    Z[t]=z//prev
    for j in ii:v[j]=(d*v[j]-row[j]*k)//prev
   for j in ii:
    k=M[j][i]
    for l in range(j,n):
     z=(d*M[j][l]-k*row[l])//prev;M[j][l]=M[l][j]=z
   prev=d
  kept=[w for w,k in zip(kept,ok)if k]
 return kept
def lowerbox(r,ds,ms):
 idx=[[i for i,(t,k)in enumerate(ds)if condition(t,k,w)]for w in ms]
 lo=[0]*len(ms);hi=[1 if w.bit_count()>=3 else 99 for w in ms]
 while True:
  dl=r.copy();du=[-a for a in r]
  for j,ii in enumerate(idx):
   for i in ii:dl[i]-=lo[j];du[i]+=hi[j]
  if min(dl,default=-1)<0 or min(du,default=-1)<0:return None
  a=[max(lo[j],hi[j]-min(du[i]for i in ii))for j,ii in enumerate(idx)]
  b=[min(hi[j],lo[j]+min(dl[i]for i in ii))for j,ii in enumerate(idx)]
  if any(y>x for y,x in zip(a,b)):return None
  if a==lo and b==hi:return lo,hi,idx,dl
  lo,hi=a,b
def truefields(B,w):
 n=len(B);bits=[(w>>j)&1 for j in range(n)];need=[2-m-(b&w).bit_count()for m,b in zip(bits,B)]
 fhb=sum(1<<j for j in range(n)if not FN>>j&1 and not B[j]&FN)
 qb=sum(1<<j for j in range(16,n)if not B[j]&65535);hs=sum(1<<j for j in range(16,n)if(B[j]&255).bit_count()==2)
 P=bits+[int(not w&FN),int(not w&65535),1];ww=14-w.bit_count()
 G=need+[3*int(bool(w&FN))-(w&fhb).bit_count(),(w&hs).bit_count()+3*(w&255).bit_count()-2-(w&qb).bit_count(),ww]
 return P+[1-e for e in P[:-1]],G+[ww-e for e in G[:-1]]
def lift(B,ms,m,hi):
 n=len(B);A=[v|((1<<n)if m>>j&1 else 0)for j,v in enumerate(B)]+[m];out=[]
 ps=[j for j in range(n)if m>>j&1]
 forb=sum(1<<j for j in range(n)if 2-(m>>j&1)-(B[j]&m).bit_count()==0)
 full=[(1<<i)|(1<<j)for a,i in enumerate(ps)for j in ps[a+1:]if (B[i]&B[j]).bit_count()+1>=2-(B[i]>>j&1)]
 for k,w in enumerate(ms):
  if not hi[k] or (m==w and hi[k]<2) or (m&w).bit_count()>2 or any(w&f==f for f in full):continue
  out.append(w)
  if (m&w).bit_count()>1 or w&forb or (not m&FN and not w&FN):continue
  if any((B[i]&w).bit_count()>=2-(w>>i&1)for i in ps):continue
  out.append(w|(1<<n))
 return A,out
def checknode(B,ms,pr,cnt):
 if spectral:ms=integer_psd(B,ms)
 cnt[pr if isinstance(pr,str)else pr[0]]+=1
 r,ds=descriptor(B);bs=lowerbox(r,ds,ms)
 if pr=='i':assert bs is None;return
 assert bs is not None
 lo,hi,idx,dl=bs
 if pr[0]=='b':
  _,k,sub=pr;J=[v for v,_ in sub];assert len(set(J))==len(J)
  if k<0:assert len(J)==1 and lo[J[0]]>0
  else:assert r[k]>0 and set(J)=={i for i in range(len(ms))if hi[i]>0 and k in idx[i]}
  for i,t in sub:
   b,ws=lift(B,ms,ms[i],hi);checknode(b,ws,t,cnt)
  return
 assert pr[0]in ['r','p'];p=dict(pr[1]);assert len(p)==len(pr[1]);v=[sum(p.get(h,0)for h in jj)for jj in idx]
 target=sum(dl[i]*a for i,a in p.items());fields={}
 if pr[0]=='r':
  fields=[truefields(B,w)for w in ms];n=len(B)
  used={}
  for (i,j,X),mult in pr[2]:
   assert mult>0 and len(set(X))==len(X)
   if i not in used:
    pi,gi=fields[i];m=ms[i]
    # Full neighbor compatibility: existing core/common-neighbor upper bounds, independent Fano blanks, and every zero color quota.
    u0={k for k,(c,z)in enumerate(zip(pi,gi))if k!=n+2 and z==0}
    ne=[]
    for u,w in enumerate(ms):
     if (m&w).bit_count()>1 or (not m&FN and not w&FN):continue
     pu,gu=fields[u]
     if any(pu[k]for k in u0) or any(pi[k]and gu[k]==0 for k in range(len(pi)) if k!=n+2):continue
     ne.append(u)
    used[i]=ne
   z=[u for u in used[i]if fields[u][0][j]];S=set(X)
   assert S<=set(z) and i not in z
   # H·x <= 0, extremal min chosen at discovery is not needed; any S is sound.
   ii=fields[i][1][j]-sum(hi[u]for u in S);target+=mult*ii*lo[i];v[i]-=mult*ii
   for u in z:
    if u not in S:
     target-=mult*hi[i]*lo[u];v[u]+=mult*hi[i]
 upper=sum((b-a)*max(0,y)for a,b,y in zip(lo,hi,v))
 assert target>upper,(target,upper)

import json,base64,zlib,sys
D=json.load(open(sys.argv[1]))
expected={'7.6','42.0','70.22','71.0','75.0','76.7','81.2','142.1','152.1'}
assert set(D)==expected
seen=set()
for j,B in enumerate(join(bb[0],cc[0])):
 if not any(key.startswith(str(j)+'.')for key in D):continue
 for k,v in enumerate(highwords(B)):
  key=str(j)+'.'+str(k)
  if key not in D:continue
  tag,data=D[key];assert tag in ('n','s');spectral=tag=='s'
  tree=json.loads(zlib.decompress(base64.b64decode(data)));cnt=C.Counter()
  checknode(get30(B,v),expand30(B,v)[2],tree,cnt);seen.add(key);print('PASS',key,dict(cnt),flush=True)
assert seen==expected
