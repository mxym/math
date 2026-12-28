"""Zhang, Yongxian. Enumerate all one-axis path-refund-14 support families."""
import itertools as it
from collections import Counter
from pathlib import Path
V=range(8); rows=[53,77,83,106,154,166,169,212]
W=tuple(sum(1<<i for i in V if rows[i]>>j&1)for j in V)
deck=[x<<8 for x in rows]+list(W)
def indices(t):return [i for i in range(t.bit_length())if t>>i&1]
def act(m,g):return sum(1<<g[k]for k in indices(m))
def auto():
 for p in it.permutations(V):
  t=[act(c,p)for c in W]
  if set(t)==set(W):yield p+tuple(8+W.index(v)for v in t)
  if set(t)==set(rows):yield tuple(8+k for k in p)+tuple(rows.index(v)for v in t)
def labelled():
 d=[[a for a in it.combinations(range(off,off+8),2)if(deck[a[0]]&deck[a[1]]).bit_count()==1]for off in (0,8)]
 options={}
 for a,b in it.product(*d):
  m=sum(1<<x for x in a+b);deg=[(deck[x]&m).bit_count()for x in a+b]
  if max(deg)<=1:options[a,b]=(m,deg)
 for perm in it.permutations(d[1]):
  pairs=list(zip(d[0],perm))
  if not all(p in options for p in pairs):continue
  counts=Counter((u,v)for a,b in pairs for u in a for v in b)
  if any(n>2-(deck[u]>>v&1)for (u,v),n in counts.items()):continue
  hv=[0]*16;H=[]
  for a,b in pairs:
   m,deg=options[a,b];H.append(m)
   for u,e in zip(a+b,deg):hv[u]+=1-e
  if max(hv)<=1 and sum(hv)==14:yield H
def write():
 A=list(auto());assert len(A)==16
 seen=set();out=[];allhs=list(labelled());assert len(allhs)==32
 for H in allhs:
  z=tuple(sorted(H))
  if z in seen:continue
  orb={tuple(sorted(act(m,p)for m in H))for p in A};assert len(orb)==8;seen|=orb
  n=[];rem=set(z)
  while rem:
   f=max(rem,key=lambda i:(32*sum((i&j).bit_count()**2 for j in n)+sum((i&j).bit_count()**2 for j in z if i!=j),i));n.append(f);rem.remove(f)
  grp=sorted({tuple(n.index(act(m,p))for m in n)for p in A if set(n)=={act(m,p)for m in n}})
  assert len(grp)==2 and grp[0]==tuple(V)
  out.append((n,grp))
 assert seen==set(tuple(sorted(s))for s in allhs)and len(out)==4
 return ''.join(' '.join(map(str,(i,len(g),*W,*n,*(k for p in g for k in p))))+'\n'for i,(n,g)in enumerate(out))
if __name__=='__main__':print(write(),end='')
