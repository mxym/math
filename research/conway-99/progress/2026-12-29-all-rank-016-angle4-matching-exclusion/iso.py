import runpy,itertools,collections
from pathlib import Path
P=runpy.run_path(str(Path(__file__).with_name('deck.py')));A,root,elig,au=P['A'],P['root'],P['eligible'],P['autos']
def dual():
 for qq in itertools.permutations(range(8,16)):
  cc=[]
  for i in range(8,16):
   t=sum(1<<qq[j]for j in range(8)if A[i]>>j&1)
   if t not in A[:8]:break
   cc.append(A[:8].index(t))
  if len(cc)==8:return tuple(qq)+tuple(cc)
du=dual();assert du is not None
def reps(k):
 pp=root(k);r=pp[0];pats=[]
 for pi in itertools.permutations(range(4)):
  sw=pi[0]>=2
  if not all((pi[i]>=2)==(sw^(i>=2))for i in range(4)):continue
  if any((A[r[a]]>>r[b]&1)!=(A[r[pi[a]]]>>r[pi[b]]&1)for a,b in itertools.combinations(range(4),2)):continue
  perm=[]
  for o in pp:
   u=tuple(du[o[pi[t]]] if sw else o[pi[t]]for t in range(4));v=min(tuple(z[i]for i in u)for z in au());perm.append(pp.index(v))
  pats.append(perm)
 orig=elig(k);groups=collections.defaultdict(list)
 for j,(a,b) in enumerate(orig):
  ii= min(orig.index(tuple(sorted((w[a],w[b])))) for w in pats)
  groups[ii].append(j)
 return groups
if __name__=='__main__':
 for k in (0,1):print(k,reps(k))
