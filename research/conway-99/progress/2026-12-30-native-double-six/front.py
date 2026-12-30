import itertools as it
from collections import defaultdict,Counter
from pathlib import Path
def gen():
 pats=[i for i in range(64) if (i&7).bit_count()==(i>>3).bit_count()]
 assert len(pats)==20
 bins=defaultdict(list)
 for rows in it.combinations_with_replacement(pats,3):
  if rows[1]==0:continue
  d=tuple(sum(r>>i&1 for r in rows)for i in range(6));bins[d].append(rows)
 def rep(v):
  a=tuple(sorted(v[:3]));b=tuple(sorted(v[3:]));return a+b if a<=b else b+a
 perm=[p+q for p in it.permutations(range(3))for q in it.permutations(range(3,6))]
 lx=[]
 for pp in perm:
  for p in (pp,pp[3:]+pp[:3]):lx.append([sum(((v>>i)&1)<<j for j,i in enumerate(p))for v in range(64)])
 def transpose(v):return tuple(sum((r>>i&1)<<j for j,r in enumerate(v))for i in range(6))
 S=set();raw=0;valid=0
 for d,v in bins.items():
  if sum(x==0 for x in d[:3])>1 or sum(x==0 for x in d[3:])>1:continue
  for a,b in it.combinations_with_replacement(v,2):
   w=a+b;raw+=1
   if w in S:continue
   orb={rep([l[x]for x in t])for l in lx for t in (w,transpose(w))}
   S.update(orb);valid+=1;yield min(orb)
 print('raw',raw,'shapes',valid)
def graph(w):
 t=0
 for j in range(12):
  for i in range(j):
   e=i//3==j//3 if i//6==j//6 else w[i]>>(j-6)&1
   if e:t|=1<<(j*(j-1)//2+i)
 return t
if __name__=='__main__':
 shapes=sorted(gen());P=Path('double6');P.mkdir(exist_ok=True);(P/'matrix.txt').write_text(''.join(' '.join(map(str,w))+'\n'for w in shapes));(P/'graphs.txt').write_text(''.join(f'{graph(w)>>64} {graph(w)%(1<<64)}\n'for w in shapes))

