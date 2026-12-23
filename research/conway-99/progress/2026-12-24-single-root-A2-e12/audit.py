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
