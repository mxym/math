"""Complete signed test for common light partners of one heavy pair; C++ checkers are unmodified."""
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
  for app in ('enumerate','simultaneous','receipts','edges','heavy'):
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
  U={(h,(j,))for h in range(163)for j in range(80)}
  L=phase(U,'simultaneous');L=phase(L,'receipts');store('single.dat',L)
  Q={(h,(i,j))for h,(i,)in L for j in range(i+1,80)if (h,(j,))in L and atlas.adj[i]>>j&1}
  P=phase(Q,'simultaneous');P=phase(P,'receipts');store('pairs.dat',P)
  run=subprocess.run([str(t/'enumerate'),'2','5','single.dat','pairs.dat'],check=True,capture_output=True,text=True)
  lines=run.stdout.splitlines();raw=[parse(l)for l in lines if l.startswith('C ')];cts=Counter(h for h,a in raw)
  assert all(len(a)==5 for h,a in raw)and len(raw)==len(set(raw))
  hdr=[tuple(map(int,l.split()[1:]))for l in lines if l.startswith('H ')]
  assert hdr==[(h,cts[h])for h in range(163)] and len(lines)==163+len(raw)
  reps=set(part(set(raw)).values());print('five-fold front labelled/orbits',len(raw),len(reps),flush=True)
  L=check(reps,'simultaneous');A=check(L,'receipts');B=check(A,'heavy');assert not B
  print('Common five-fold neighbour families of a genuine heavy pair: 0',flush=True)
  C=check(A,'edges');print('General five-fold tuples not excluded by final ordinary edges:',len(C),flush=True)
  for u in sorted(C):print(fmt(u).strip(),flush=True)
  print('All rank-38 palettes: at most four common light neighbours of a genuine heavy pair. PASS',flush=True)
if __name__=='__main__':main()
