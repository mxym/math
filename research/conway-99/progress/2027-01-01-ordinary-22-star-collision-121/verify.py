from pathlib import Path
from itertools import combinations,permutations,combinations_with_replacement
from tempfile import TemporaryDirectory
from subprocess import run
p=Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
 exe=Path(tmp)/'enumerate'
 run(['g++','-O2','-std=c++17',str(p/'enumerate.cpp'),'-o',str(exe)],check=True)
 run([str(exe)],check=True)
# Reverse choice of labels: for every labelled high graph choose its missing edges.
for h,L,expected in [(5,7,0),(6,6,1),(7,5,8)]:
 E=list(combinations(range(h),2));ix={e:i for i,e in enumerate(E)};q=len(E)
 maps=lambda C:sum(1<<ix[e]for e in combinations(C,2))
 C4=[(C,maps(C))for C in combinations(range(h),4)]
 target=35-4*L;covered=set();norbit=ntuple=surv=0
 for missing in combinations(range(q),q-target):
  g=(1<<q)-1-sum(1<<i for i in missing)
  if g in covered:continue
  cl=[C for C,mask in C4 if g&mask==mask]
  if {v for C in cl for v in C}!=set(range(h)):continue
  norbit+=1
  for pi in permutations(range(h)):
   covered.add((1<<q)-1-sum(1<<ix[tuple(sorted((pi[E[i][0]],pi[E[i][1]])))]for i in missing))
  ds=[sum(v in e for i,e in enumerate(E)if g>>i&1)for v in range(h)]
  for fam in combinations_with_replacement(cl,L):
   ntuple+=1
   if all(d+sum(v in C for C in fam)>=7 for v,d in enumerate(ds)):surv+=1
 print('high sites, covering high-graph orbits, all low-clique multisets, survivors:',h,norbit,ntuple,surv,flush=True)
 assert norbit==expected and not surv
print('PASS: k=12,j=5,m=22,s=35 forces P >= 121.')
