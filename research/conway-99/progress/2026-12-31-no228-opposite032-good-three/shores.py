from itertools import product,combinations,permutations
from collections import Counter,defaultdict
import sys,subprocess
import json
from pathlib import Path
V=range(16);pp=list(combinations(range(4),2));ip=[[2*(k>>i&1)-1 for i in range(4)] for k in V]
mom=[tuple(s)+tuple(s[i]*s[j] for i,j in pp) for s in ip];sig=lambda a:tuple(sum(mom[i][c]for i in a)for c in range(10))
def balanced_marks(a):
 out=set()
 for ids in combinations(range(12),4):
  mask=tuple(a[k]for k in ids);s=sig(mask)[:4]
  if s==sig(a)[:4]:out.add(mask)
 return sorted(out)
def halves():
 H=defaultdict(list);T=Counter()
 for mask in range(65536):
  dup=[i for i in V if mask>>i&1];k=len(dup);c=12-2*k
  if c<0 or any(mask>> (i^1<<b)&1 for i in dup for b in range(4)):continue
  rest=[i for i in V if i not in dup and all((i^1<<b)not in dup for b in range(4))]
  if len(rest)<c:continue
  for q in combinations(rest,c):
   a=tuple(sorted(dup+dup+list(q)));s=sig(a);T['all']+=1
   if max(map(abs,s[:4]))>4:continue
   H[s].append(a);T['abs4']+=1
 return H,T
def tr(m,g):return g[m]
def full(g,a):return tuple(sorted(g[i]for i in a))
G=[tuple(sum((i>>p[k]&1)<<k for k in range(4))^x for i in V)for p in permutations(range(4))for x in V]
def canonpair(a,b):
 return min(min((full(g,a),full(g,b)),(full(g,b),full(g,a)))for g in G)
def main():
 H,T=halves();print(T,len(H),flush=True);A=set();n=0
 for k,vs in H.items():
  for a in vs:
   for b in H.get(k[:4]+tuple(-v for v in k[4:]),[]):
    n+=1
    if a>b or (a,b)in A:continue
    for g in G:
     x=full(g,a);y=full(g,b);A.add(min((x,y),(y,x)))
 print('pairs ordered',n,'unique unordered',len(A),flush=True)
 reps=[]
 while A:
  a,b=min(A)
  for g in G:
   x=full(g,a);y=full(g,b);A.discard(min((x,y),(y,x)))
  reps.append((a,b))
 print('orbits',len(reps),flush=True)
 spec=[]
 for a,b in reps:
  ma=balanced_marks(a);mb=balanced_marks(b)
  if not ma or not mb:continue
  q=[(g,flip)for g in G for flip in (0,1)if (full(g,b if flip else a),full(g,a if flip else b))==(a,b)]
  pairs0={(x,y)for x in ma for y in mb}
  while pairs0:
   x,y=min(pairs0);spec.append((a,b,x,y))
   for g,flip in q:pairs0.discard((full(g,y if flip else x),full(g,x if flip else y)))
 print('marked orbits',len(spec),flush=True)
 assert T=={'all':2704,'abs4':2704} and len(H)==2353 and n==2480 and len(reps)==36 and len(spec)==502
 selected=[]
 for i,(a,b,x,y) in enumerate(spec):
  if any(sum((s^t).bit_count()>=3 for t in bb)<2 for aa,bb in ((x,y),(y,x)) for s in aa):continue
  def join(a,x):return list(x)+list((Counter(a)-Counter(x)).elements())
  selected.append([i,*join(a,x),*join(b,y)])
 assert len(selected)==37
 batch=''.join(' '.join(map(str,row))+'\n' for row in selected)
 out=subprocess.run([sys.argv[1]],input=batch,text=True,capture_output=True,check=True).stdout
 ret=[list(map(int,line.split())) for line in out.splitlines()]
 assert len(ret)==37 and [r[0] for r in ret]==[a[0] for a in selected]
 assert all(not passed for _,passed,*_ in ret) and sum(r[2] for r in ret)==37
 print('PASS: 502 marked forms -> 37 have free degree >=2 -> 0; all 37 fail necessary local stars at depth 0.')
if __name__=='__main__':main()
