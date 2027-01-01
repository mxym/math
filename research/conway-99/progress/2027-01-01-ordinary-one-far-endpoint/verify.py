"""Complete signed one-far/two-near search with literal unit-field shifts."""
from pathlib import Path
import tempfile,subprocess,os,shutil,re
from collections import Counter
import runpy,types
atlas=types.SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().with_name("atlas.py"))))
D=Path(__file__).resolve().parent
def main():
 with tempfile.TemporaryDirectory() as s:
  os.chdir(s);t=Path(s);R,pp=atlas.make_host_atlas();print('Generated 1,820 physical hosts in 163 orbits and all reverse-host boards.',flush=True)
  cc=shutil.which('g++');assert cc
  for app in ('simultaneous','receipts','final'):
   subprocess.run([cc,'-std=c++17','-O3',str(D/(app+'.cpp')),'-o',str(t/app)],check=True)
  def parse(l):
   v=l.split();assert v[0]=='C';h,*z=map(int,v[1:]);assert 0<=h<163 and all(0<=i<80 for i in z) and len(z)==len(set(z));return h,tuple(sorted(z))
  def fmt(u):h,z=u;return 'C '+str(h)+' '+' '.join(map(str,z))+'\n'
  def store(f,U):Path(f).write_text(''.join(fmt(u)for u in sorted(U)))
  K={(s,u,v):i for i,(s,u,v,*_)in enumerate(atlas.S)}
  def label(p,s,u,v):
   a,b=p[u],p[v]
   if a>=8:a,b=b,a
   return K[atlas.keyperm(s,p),a,b]
  acts=[tuple(label(p,s,u,v)for s,u,v,*_ in atlas.S)for p in pp];assert all(sorted(z)==list(range(80)) for z in acts)
  G=[[act for p,act in zip(pp,acts)if set(atlas.keyperm(m,p)for m in H)==set(H)]for H in R]
  def part(U):
   pi={}
   for h,a in sorted(U):
    if (h,a)not in pi:
     O={(h,tuple(sorted(perm[j]for j in a)))for perm in G[h]};assert O<=U;m=min(O)
     for v in O:pi[v]=m
   assert set(pi)==U;return pi
  def check(U,app):
   store('targets',U)
   out=subprocess.run([str(t/app),'targets'],capture_output=True,text=True,check=True)
   L={parse(l)for l in out.stdout.splitlines()}
   assert L<=U and len(L)==len(out.stdout.splitlines())
   log=out.stderr.strip().splitlines();assert log
   for l in log[:-1]:assert re.fullmatch(r'at [0-9]+ live [0-9]+ nodes [0-9]+',l),l
   assert re.fullmatch(str(len(U))+' checked; '+str(len(L))+r' survive; nodes [0-9]+ total( treeNodes [0-9]+ limits [0-9]+)?',log[-1]),log[-1]
   print(app,log[-1],flush=True);return L
  def phase(U,app):
   pi=part(U);P=check(set(pi.values()),app);L={v for v,r in pi.items()if r in P};print('labelled',len(U),len(L),flush=True);return L
  from itertools import combinations
  far={i for i,(_,a,b,*_)in enumerate(atlas.S)if not(atlas.A[a]>>b&1)};near=set(range(80))-far;assert len(far)==32
  F=phase({(h,(i,))for h in range(163)for i in far},'simultaneous');F=phase(F,'receipts')
  def adj(i,j):return bool((atlas.adj[i]>>j)&1)
  N={(h,(j,))for h,(i,)in F for j in near if adj(i,j)}
  N=phase(N,'simultaneous');N=phase(N,'receipts')
  C={(h,tuple(sorted((i,j)))) for h,(i,)in F for j in near if (h,(j,))in N and adj(i,j)}
  C=phase(C,'simultaneous');C=phase(C,'receipts')
  pairs=lambda v:tuple(sorted(v))
  def pool(h,i):return [j for j in sorted(near)if (h,pairs((i,j)))in C]
  P={(h,(u,v))for h,(i,)in F for u,v in combinations(pool(h,i),2) if adj(u,v)}
  P=phase(P,'simultaneous');P=phase(P,'receipts')
  for size in (3,):
   T={(h,pairs((i,)+Q))for h,(i,)in F for Q in combinations(pool(h,i),size-1) if all((h,b)in P for b in combinations(Q,2))}
   O=set(part(T).values())
   print('Exactly one far in',size,'partners. Labelled/orbits:',len(T),len(O),flush=True)
   L=check(O,'final');assert not L
  print('All one-far/two-near host orbits excluded; a far endpoint has at most one near partner. PASS',flush=True)
if __name__=='__main__':main()
