#!/usr/bin/env python3
"""Integer-only checker of single-root A2 cells. Python stdlib + Node.js.
Usage: python verify.py mother.js bundle.txt GROUP MOD SHARD.
bundle.txt is concatenation of raw stream chunks in numerical order. GROUP rows 0..2,
where present. No floating-point or solver is used; any OPEN is returned, never counted.
For a prefix check pass --prefix as seventh argument; do not treat prefix as complete.
"""
import sys,json,zlib,base64,itertools,subprocess,collections,re
from functools import lru_cache
P=((0,1),(0,2),(1,2));COL=511
def h(w,k):
 i,j=P[k];return (w>>(9*i)&15).bit_count()+(w>>(9*j)&496).bit_count()
def system(g,cand):
 n=len(g);zero=[0]*n;rhs=[99-n];price_index=[None];bud=[1,1,1];dct={}
 kills=[0,0,0];high=[0,0,0]
 for i,x in enumerate(g):
  rhs.append(14-x.bit_count());price_index.append(1<<i)
  for j in range(i):
   t=2-((x>>j)&1)-(x&g[j]).bit_count()
   assert t>=0;dct[i,j]=t
   if not t:zero[i]|=1<<j;zero[j]|=1<<i
   rhs.append(t);price_index.append((1<<i)|(1<<j))
  for k,(a,b) in enumerate(P):
   if i//9 not in (a,b):
    z=h(x,k)
    if z>=2:kills[k]|=1<<i
    if z==3:high[k]|=1<<i;bud[k]-=1
 bound=len(rhs);rhs+=bud;price_index += [-1,-2,-3]
 W=[]
 for w in cand:
  bad=False;t=w
  while t:
   v=t&-t;i=v.bit_length()-1;t-=v
   if zero[i]&w:bad=True;break
  if bad:continue
  if any((x&w).bit_count() > 2-((w>>i)&1) for i,x in enumerate(g)):continue
  for k,(a,b) in enumerate(P):
   z=h(w,k)
   if z>=2 and w&high[k]:bad=True;break
   if z==3:
    if bud[k]<=0 or w&kills[k]:bad=True;break
    support=w&((COL<<(9*a))|(COL<<(9*b)))
    while support:
     t=support&-support;i=t.bit_length()-1;support-=t
     if (g[i]&w&((COL<<(9*a))|(COL<<(9*b)))).bit_count()!=1:bad=True;break
    if bad:break
  if not bad:W.append(w)
 assert len(set(W))==len(W)
 return rhs,price_index,bound,W,dct
def val(tag,w):
 return 1 if tag is None else int((w&tag)==tag) if tag>=0 else int(h(w,-1-tag)==3)
def whole_stars(g,W,i):
 n=len(g);P=1<<i;deg=14-g[i].bit_count();B=C=0
 for j in range(n):
  z=2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()
  if i!=j and z>=1:B|=1<<j
  if i!=j and z==2:C|=1<<j
 V=[w^P for w in W if w&P and not((w^P)&~B)]
 sat={a:sum(1<<j for j in range(n) if ((a|P)&g[j]).bit_count()==2-((a|P)>>j&1)) for a in V}; H={a:[h(a|P,k) for k in range(3)] for a in V}
 def pairs(Y):
  if not Y:return True
  x=Y[0]
  for k in range(1,len(Y)):
   z=Y[k]
   if x&z or sat[x]&(z|P) or sat[z]&(x|P):continue
   if any(max(a,b)>=3 and min(a,b)>=2 for a,b in zip(H[x],H[z])):continue
   if pairs(Y[1:k]+Y[k+1:]):return True
  return False
 out=[]
 def dfs(lo,tw,F,S):
  if len(S)>deg:return
  if not lo:
   r=deg-len(S)
   if r and 0 not in V:return
   s=S+[0]*r
   if pairs([x for x in s if not x&g[i]]):out.append(sorted(x|P for x in s))
   return
  if len(S)==deg or lo.bit_count()+tw.bit_count()>8*(deg-len(S)):return
  v=10**10
  for j in range(n):
   bit=1<<j
   if lo&bit:
    a=[x for x in F if x&bit];u=len(a)*(len(a)+1)//2 if tw&bit else len(a)
    if u==0:return
    if u<v:
     v,root,opts=u,bit,a
     if v==1:break
  for L in (itertools.combinations_with_replacement(opts,2) if tw&root else ((z,) for z in opts)):
   if len(L)==2 and (L[0]&L[1]).bit_count()>1:continue
   a,b=lo,tw
   for y in L:
    if y&~a:break
    a&=~(y&~b);b&=~y
   else:dfs(a,b,[x for x in F if not x&~a and all((x&y).bit_count()<=1 for y in L)],S+list(L))
 dfs(B,C,V,[]);return out

def check(g,cand,T,count):
 b,tags,n,W,D=system(g,cand); assert len(T)>=2
 if T[0]=='I':
  code,v=T[1];assert code in (0,1)
  rr=[(v,-1)] if code==0 else v
  assert rr and len(set(i for i,a in rr))==len(rr) and all(type(i)==type(a)==int and 0<=i<len(b) and a and (i<n or a>0) for i,a in rr)
  pairs=[(tags[i],a) for i,a in rr]
  assert sum(b[i]*a for i,a in rr)<0
  assert all(sum(val(t,w)*a for t,a in pairs)>=0 for w in W)
  count['missing' if code==0 else 'dual']+=1;return
 if T[0] in ('Z','X'):
  assert (T[0],len(T)) in (('Z',2),('X',3))
  # Rebuild every column support as an explicit incidence list, then the distinct
  # triple upper bounds in lexicographic order of their lists of column ordinals.
  M=len(W);rows=[[] for _ in b];trip={}
  for a,w in enumerate(W):
   for i,t in enumerate(tags):
    if val(t,w):rows[i].append(a)
   for tri in itertools.combinations([i for i in range(len(g)) if w>>i&1],3):trip.setdefault(tri,[]).append(a)
  upper=[min([b[i] for i,t in enumerate(tags) if val(t,w)]+([1] if w.bit_count()>=3 else [])) for w in W]
  extra=sorted(set(tuple(A) for A in trip.values() if len(A)>1))
  rows+=list(extra);b=b+[1]*len(extra)
  def interval(lo,hi,proof):
   feasible=True
   while feasible:
    l2=lo.copy();u2=hi.copy()
    for i,R in enumerate(rows):
     l=sum(lo[j] for j in R);u=sum(hi[j] for j in R)
     if l>b[i] or (i<n and u<b[i]):feasible=False;break
     for j in R:
      u2[j]=min(u2[j],lo[j]+b[i]-l)
      if i<n:l2[j]=max(l2[j],hi[j]+b[i]-u)
    if any(a>c for a,c in zip(l2,u2)):feasible=False
    if (lo,hi)==(l2,u2):break
    lo,hi=l2,u2
   if not feasible:
    assert proof==['F'];count['integer-interval']+=1;return
   if proof[0]=='L':
    coeff=proof[1];assert len({i for i,v in coeff})==len(coeff) and all(type(i)==type(v)==int and 0<=i<len(rows) and (i<n or v>=0) for i,v in coeff)
    C=[0]*M;target=0
    for i,v in coeff:
     target+=b[i]*v
     for j in rows[i]:C[j]+=v
    assert sum(min(x*a,x*b) for x,a,b in zip(C,lo,hi))>target
    count['integer-price']+=1;return
   assert len(proof)==5 and proof[0]=='C';_,j,k,a,c=proof;assert 0<=j<M and lo[j]<=k<hi[j]
   H=hi.copy();H[j]=k;L=lo.copy();L[j]=k+1;count['multiplicity-split']+=1
   interval(lo.copy(),H,a);interval(L,hi.copy(),c)
  if T[0]=='Z':interval([0]*M,upper,T[1]);return
  _,center,leaves=T;X=whole_stars(g,W,center);assert len(leaves)==len(X)
  count['complete-stars']+=len(X)
  for Y,p in zip(X,leaves):
   C=collections.Counter(Y);L=[0]*M;U=upper.copy()
   for j,w in enumerate(W):
    if w>>center&1:L[j]=U[j]=C[w]
   if any(L[j]>upper[j] for j in range(M)):assert p==['OUT']
   else:interval(L,U,p)
  return
 if T[0]=='S':
  assert len(T)==3 and T[1]
  for deletions in T[1]:
   K=set(W);remove=set()
   for a,proof in deletions:
    assert a in K and a not in remove;remove.add(a)
    t=[2-((a>>i)&1)-(a&g[i]).bit_count() for i in range(len(g))]
    Q=[14-a.bit_count()]+t; sat=sum(1<<i for i,v in enumerate(t) if v==0)
    ha=[h(a,k) for k in range(3)]
    def neighbour(x):
     if a&x and (a&x).bit_count()>=2 or x&sat:return False
     for i,gi in enumerate(g):
      if a>>i&1 and (x&gi).bit_count()+(x>>i&1)>=2:return False
     return not any((ha[k]>=3 and h(x,k)>=2) or (ha[k]>=2 and h(x,k)>=3) for k in range(3))
    md,rr=proof;assert md in (0,1)
    if md==0:rr=[(rr,-1)]
    assert rr and all(type(i)==type(v)==int and 0<=i<=len(Q) and (i<len(Q) or v>=0) for i,v in rr) and len({i for i,v in rr})==len(rr)
    assert sum(Q[i]*v for i,v in rr if i<len(Q))<0
    for x in W:
     if neighbour(x):assert sum(v for i,v in rr if i==0 or (0<i<len(Q) and x>>(i-1)&1))>=0
   W=[a for a in W if a not in remove];count['outside-word-eliminations']+=len(remove)
  check(g,W,['I',T[2]],count);return
 assert len(T)==6 and T[0]=='T';_,mode,i,j,choices,children=T
 assert i>j>=0 and (i,j) in D and D[i,j]>0 and mode in (0,1)
 S=set(choices);m=(1<<i)|(1<<j);L=[w for w in W if w&m==m];assert S.issubset(L) and len(S)==len(choices)==len(children)
 if mode==0:assert S==set(L)
 else:
  assert D[i,j]==2
  assert all((s&t)!=m for num,s in enumerate(L) if s not in S for t in L[num:] if t not in S)
 count['branch'+str(mode)]+=1;bit=1<<len(g); ext=[x+y for x in W for y in (0,bit)]
 for w,ch in zip(choices,children):
  gg=[u+(bit if w>>i&1 else 0) for i,u in enumerate(g)]+[w]
  check(gg,ext,ch,count)
def main():
 src,cert,row,mod,sh=sys.argv[1:6];prefix=len(sys.argv)>6 and sys.argv[6]=='--prefix'
 rx=re.compile(r'^E12 ([012]) ([34]) ([34]) ([0-9]+) (OPEN|[a-zA-Z0-9+/]+=*)$')
 data={};opens=[];cnt=collections.Counter()
 for line in open(cert):
  if line.startswith('GROUP '):continue
  if not line.strip():continue
  match=rx.fullmatch(line.strip());assert match,line[:80]
  *ix,y=match.groups();key=tuple(map(int,ix));assert key not in data;data[key]=y
 pp=subprocess.Popen(['node','-e',open(src).read(),row,mod,sh],stdout=subprocess.PIPE,text=True)
 seen=set()
 for ln in pp.stdout:
  a,b,c,n,g,W=json.loads(ln);key=a,b,c,n;assert key not in seen;seen.add(key)
  if key not in data:assert prefix;continue
  if data[key]=='OPEN':opens.append(key);continue
  T=json.loads(zlib.decompress(base64.b64decode(data[key])));check(g,W,T,cnt)
 assert pp.wait()==0 and set(data)<=seen and (prefix or set(data)==seen)
 print('PASS',len(data)-len(opens), 'certified of',len(seen),'orbits; OPEN',opens,'nodes',dict(cnt))
if __name__=='__main__': main()
