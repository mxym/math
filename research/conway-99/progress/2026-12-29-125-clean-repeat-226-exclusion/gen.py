from itertools import product,permutations,combinations
from collections import Counter
def ids(m):
 while m:x=m&-m;yield x.bit_length()-1;m-=x
def perm(m,t):return sum(1<<t[i] for i in ids(m))
def graph(a,p,q,root):
 A=[0]*12
 def edge(x,y):A[x]|=1<<y;A[y]|=1<<x
 edge(0,1);edge(2,3)
 for t in ids(a):u,v=divmod(t,3);edge(4+u,7+v)
 for k,(m,r) in enumerate(((p,0),(q,root))):
  edge(10+k,r)
  for i in ids(m):edge(4+i,10+k)
 return A
G=[]
for ps,qs,s in product(permutations(range(3)),permutations(range(3)),range(2)):
 cm=list(ps)+[3+j for j in qs]
 if s:cm=[(j+3)%6 for j in cm]
 am=[(qs[v]*3+ps[u] if s else ps[u]*3+qs[v])for u,v in product(range(3),repeat=2)]
 G.append(([perm(m,cm)for m in range(64)],[perm(m,am)for m in range(512)]))
def raw(root):
 cs=[i for i in range(64)if i&7 and i>>3]
 sk=set()
 for p,q in combinations(cs,2):
  if (p&q).bit_count()+int(root==0)>2:continue
  for a in range(512):
   if not 1<=a.bit_count()<=4:continue
   gg=graph(a,p,q,root)
   if any((gg[j]&0xfc0).bit_count() for j in []):raise AssertionError
   if any((gg[i]&0x3f0).bit_count()>(gg[i]>>10).bit_count() for i in range(4,10)):continue
   if any((gg[i]&gg[j]).bit_count()>2-int((gg[i]>>j)&1)for i,j in combinations(range(12),2)):continue
   sk.add((a,p,q))
 # identical masks cannot qualify: both masks at least2 physicals, any identical size2 shared. With distinct X, possible.
 if root:
  for p in cs:
   if p.bit_count()!=2:continue
   for a in range(512):
    if not 1<=a.bit_count()<=4:continue
    gg=graph(a,p,p,root)
    if any((gg[i]&0x3f0).bit_count()>(gg[i]>>10).bit_count() for i in range(4,10)):continue
    if any((gg[i]&gg[j]).bit_count()>2-int((gg[i]>>j)&1)for i,j in combinations(range(12),2)):continue
    sk.add((a,p,p))
 return sk
def reps(root):
 d=raw(root);out=[]
 for key in sorted(d):
  if key not in d:continue
  a,p,q=key
  orb={(pa[a],*sorted((pc[p],pc[q])))for pc,pa in G}
  assert min(orb)==key and orb.issubset(d)
  out.append((key,len(orb)));d-=orb
 assert not d
 return out
if __name__=='__main__':
 for root in range(3):
  oo=reps(root);print(root,len(oo),sum(n for w,n in oo),flush=True)
