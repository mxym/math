import runpy,json,itertools,math
from collections import Counter,defaultdict
from pathlib import Path
g=runpy.run_path('rect26mom.py');supply=g['supply'];base=g['base'];ids=g['ids']
def eight(n,k0,a,b):
 H=json.load(open(f'rect26H26/{n:04}.json'))[k0];nr=len(H);ls,F,C=base(n)
 _,_,desc=supply(n,H);P=[sum(1<<i for i,z in enumerate(f)if z==t)for f in F for t in (1,-1)]
 orig=[sum((H[i]&m).bit_count()for i in ids(m))//2 for m in P]
 def sig(m):return sum(1<<(4*i)for i in ids(m))
 tar=[-4*F[0][i]-(H[i]&P[0]).bit_count()+(H[i]&P[1]).bit_count()for i in range(nr)]
 offs=sum(z<<(4*i)for i,z in enumerate(tar))
 cp=Counter();total=0;joined=[]
 def pool(v):
  atoms=[c for c in desc if c[3]==v]
  s,t=(0,3)if v>0 else(1,2)
  tab=defaultdict(list)
  vps=[sig(c[0])for c in atoms];crosss0=[(c[0]&P[s]).bit_count()for c in atoms];crosst0=[(c[0]&P[t]).bit_count()for c in atoms];avail=set((i,k)for i in range(len(atoms))for k in range(i,len(atoms))if(atoms[i][0]&atoms[k][0]).bit_count()<=2)
  for ix in itertools.combinations_with_replacement(range(len(atoms)),4):
   if any(j not in avail for j in itertools.combinations(ix,2)):continue
   kk=a-orig[s]-sum(crosss0[i]for i in ix)
   if not 0<=kk<=6 or kk!=b-orig[t]-sum(crosst0[i]for i in ix):continue
   asp=tuple(atoms[j]for j in ix);masks=[v[0]for v in asp]
   if any(sum((m&(1<<i|1<<j))==(1<<i|1<<j)for m in masks)>2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()for m in masks for i,j in itertools.combinations(ids(m),2)):continue
   tab[sum(vps[j]for j in ix)].append((kk,asp))
  return tab
 plus,minus=pool(1),pool(-1)
 for key,aa in plus.items():
  for (kp,p),(kn,q)in itertools.product(aa,minus.get(key-offs,())):
   masks=[c[0]for c in p+q]
   if any(sum(m>>i&1 for m in masks[:4])-sum(m>>i&1 for m in masks[4:])!=z for i,z in enumerate(tar)):continue
   if any((x&y).bit_count()>2 for x,y in itertools.product(masks[:4],masks[4:])):continue
   if any(sum((m&(1<<i|1<<j))==(1<<i|1<<j)for m in masks)>2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()for m in masks for i,j in itertools.combinations(ids(m),2)):continue
   joined.append((kp,kn,p,q));cp[kp,kn]+=1
 return len(plus),len(minus),cp,joined