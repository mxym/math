from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter,deque
def packed(j,pairs,mask):
 B=tuple(tuple(22 if i==k else 1+7*((mask>>pairs.index(tuple(sorted((i,k)))))&1) for k in range(j)) for i in range(j))
 roots=set(); valid=[]
 for t0 in product(range(3),repeat=j):
  if t0 in roots:continue
  ts={t0}; work=deque([t0]); trans={}; ok=True
  while work and ok:
   t=work.popleft(); trans[t]=[]
   for i in range(j):
    if t[i]!=2:continue
    u=tuple((4 if i==k else (B[i][k]+6)//7)-t[k] for k in range(j))
    if min(u)<0 or max(u)>2: ok=False;break
    trans[t].append((i,u))
    if u not in ts:ts.add(u);work.append(u)
   if t.count(2)>4:ok=False
  roots|=ts
  if not ok:continue
  init=(t0,1); cs={init:(0,)*j};w=deque([init]); edg=set()
  while w:
   key=w.popleft();t,s=key;c=cs[key]
   for i,u in trans[t]:
    nxt=(u,-s); dd=tuple(int(a==i)-v for a,v in enumerate(c))
    edg.add(tuple(sorted((key,nxt))))
    if nxt in cs:
     assert cs[nxt]==dd
    else:cs[nxt]=dd;w.append(nxt)
  bb=tuple(7*x-3 for x in t0);gr=[[23]+list(bb)]+[[bb[i]]+list(B[i]) for i in range(j)]
  keys=list(cs);ys=[[k[1]]+list(cs[k]) for k in keys]
  gy=[tuple(sum(v*z for v,z in zip(a,row)) for row in gr) for a in ys]
  for a,b in combinations(range(len(keys)),2):
   v=sum(x*y for x,y in zip(ys[a],gy[b]))
   if v not in (-12,-5,2,9) or (v==-12)!=(tuple(sorted((keys[a],keys[b]))) in edg):ok=False;break
  if ok:valid.append((t0,keys,ys,gr,edg))
 return valid

for j in range(1,6):
 pairs=list(combinations(range(j),2));tri=list(combinations(range(j),3));global_sur=(0,None);global_cap=(0,None);global_q=(0,None);globalavg=(F(0),None)
 for mask in range(1<<len(pairs)):
  deg=[sum(mask>>i&1 for i,ab in enumerate(pairs) if k in ab) for k in range(j)]
  if deg!=sorted(deg):continue
  opts=set();free=set()
  for t,keys,ys,gr,edg in packed(j,pairs,mask):
   n=len(keys);m=len(edg)
   if n==15:continue
   triple=set()
   for row,s in keys:
    for a,b in combinations([i for i in range(j) if row[i]==2],2):
     for c in range(j):
      if c in (a,b):continue
      w=gr[a+1][c+1]+gr[b+1][c+1]-(7*row[c]-3)
      if w==19:triple.add(tuple(sorted((a,b,c))))
   tm=sum(1<<tri.index(abc) for abc in triple)
   if tm:opts.add((n,m,tm))
   else:free.add((n,m))
  dp={(0,0):0}
  for n,m,tm in opts:
   for (bits,k),v in list(dp.items()):
    if bits&tm or k+n>54:continue
    b=(bits|tm,k+n);dp[b]=max(dp.get(b,0),v+m)
  for u in range(55):
   for (mask2,k),v in list(dp.items()):
    if k!=u:continue
    for n,m in free:
     if k+n<=54:
      b=(mask2,k+n);dp[b]=max(dp.get(b,0),v+m)
  for (bits,k),v in dp.items():
   if v-k>global_sur[0]:global_sur=(v-k,(mask,k,v,bits))
   if v>global_cap[0]:global_cap=(v,(mask,k,v,bits))
   if bits.bit_count()>global_q[0]:global_q=(bits.bit_count(),(mask,k,v,bits))
   if k and F(v,k)>globalavg[0]:globalavg=(F(v,k),(mask,k,v,bits))
 assert global_sur[0]==(0,0,0,2,4)[j-1]
 assert global_cap[0]==(27,36,42,48,54)[j-1]
 assert global_q[0]==(0,0,1,4,10)[j-1]
 print(j,"sur",global_sur,"absolute",global_cap,"q3",global_q,"avg E/V",globalavg)
