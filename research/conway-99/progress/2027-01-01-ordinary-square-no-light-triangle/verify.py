"""Full unfiltered common-square search, without looking up any previous screening outcomes."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import runpy,subprocess,tempfile,os,shutil,re
P=Path(__file__).resolve().parent
z=runpy.run_path(str(P/'atlas.py'))
S,A=z['S'],z['A'];phi=z['keyperm']
def inputs(R,autos):
 K={(s,u,v):i for i,(s,u,v,*_)in enumerate(S)}
 def relabel(p,j):
  s,u,v,*_=S[j];u,v=p[u],p[v]
  if u>=8:u,v=v,u
  return K[phi(s,p),u,v]
 acts=[[relabel(p,i)for i in range(80)]for p in autos]
 assert all(sorted(a)==list(range(80))for a in acts)
 cand={(i,j)for i,j in combinations(range(80),2)if S[i][0]==S[j][0]and S[i][1]!=S[j][1]and S[i][2]!=S[j][2]and z['adj'][i]>>j&1}
 near=lambda i: int(A[S[i][1]]>>S[i][2]&1)
 assert Counter(near(i)+near(j)for i,j in cand)=={0:12,1:8,2:20}
 raw={(h,i,j)for h in range(len(R))for i,j in cand};reps=set()
 for h,H in enumerate(R):
  g=[a for p,a in zip(autos,acts)if {phi(s,p)for s in H}==set(H)]
  for i,j in cand:
   u={(h,*sorted((a[i],a[j])))for a in g};assert u<=raw;reps.add(min(u))
 print('all three light, no restriction on the two opposition edges:',len(raw),'labelled keys;',len(reps),'orbits',flush=True)
 print('representatives by number of near root incidences:',sorted(Counter(near(i)+near(j)for h,i,j in reps).items()),flush=True)
 return sorted(reps)
def main():
 with tempfile.TemporaryDirectory()as x:
  os.chdir(x);r,p=z['make_host_atlas']();t=Path(x);U=inputs(r,p)
  (t/'targets').write_text(''.join('C %d %d %d\n'%u for u in U))
  c=shutil.which('g++');assert c
  subprocess.run([c,'-O3','-std=c++17',str(P/'final.cpp'),'-o',str(t/'final')],check=True)
  out=subprocess.run([str(t/'final'),'targets'],capture_output=True,text=True,check=True)
  last=out.stderr.strip().splitlines()[-1];print(last,flush=True)
  assert re.fullmatch(str(len(U))+r' checked; 0 survive; nodes [0-9]+ total treeNodes [0-9]+ limits 0',last)and not out.stdout.strip()
  print('No three ordinary axes on one alternating square have all three pairs light. PASS',flush=True)
if __name__=='__main__':main()
