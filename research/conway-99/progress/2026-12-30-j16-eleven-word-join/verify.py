from pathlib import Path
import os,sys,subprocess,tempfile,runpy
P=Path(__file__).resolve().parent
outer=runpy.run_path(str(P/'outer.py'));A=outer['run']();assert len(A)==32
def join(g):G=outer['embed'](g,outer['ext']);return f'{G>>64} {G%(1<<64)}'
def rank(g):
 n=16;M=[[22 if i==j else -5 if g>>outer['pos'](i,j)&1 else 4 for j in range(n)]for i in range(n)];r=0
 for j in range(n):
  p=next((i for i in range(r,n)if M[i][j]%101),None)
  if p is None:continue
  M[r],M[p]=M[p],M[r];v=pow(M[r][j]%101,-1,101)
  for i in range(r+1,n):M[i]=[(x-(M[i][j]*v)*y)%101 for x,y in zip(M[i],M[r])]
  r+=1
 return r
with tempfile.TemporaryDirectory()as w:
 d=Path(w);(d/'outer').write_text('\n'.join(join(g)for g in sorted(A))+'\n');(d/'shapes').write_text('423597760839680\n6777424033349632\n18264539859648512\n')
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',P/'join.cpp','-o',d/'join'],check=True)
 q=subprocess.run([d/'join',d/'outer',d/'shapes'],capture_output=True,check=True);logs=q.stderr.decode().splitlines();assert len(logs)==32
 g=[(int(a)<<64)|int(b)for a,b in (l.split()for l in q.stdout.splitlines())]
 print('templates with complete joins:',sum(int(l.split()[6])>0 for l in logs),'retained labeled joins',len(g),'rank census',[(r,sum(rank(x)==r for x in g))for r in sorted({rank(x)for x in g})])
 assert len(g)==93 and all(rank(x)==14 for x in g) and sum(int(l.split()[6])>0 for l in logs)==5

