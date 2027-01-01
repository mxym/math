from pathlib import Path as P
from tempfile import TemporaryDirectory
import os,sys,subprocess as sp,shutil,itertools
from collections import Counter
src=P(__file__).resolve().parent;sys.path.insert(0,str(src))
from frameiso import C,sym
def run(t,cmd,**kw):return sp.run(list(map(str,cmd)),cwd=t,check=True,text=True,**kw)
if __name__=='__main__':
 if not __debug__:raise RuntimeError('assertions required')
 with TemporaryDirectory()as tmp:
  t=P(tmp);shutil.copyfile(src/'C25.txt',t/'C25.txt')
  for f in ('front','compnull','small','uniformfast'):
   run(t,['c++','-O3','-std=c++17',src/(f+'.cpp'),'-o',t/f])
  if '--frame-only'not in sys.argv:
   expected={1:{6:280,7:1246,8:60480,9:967932,10:1699670,11:623392,12:107870,13:22204,16:896,21:8},3:{9:6552,10:22652,11:75152,12:25488,13:36400,14:16472,15:15120,16:7616,20:4032,25:50}}
   for e in (1,3):
    with (t/f'all{e}.raw').open('w')as out:a=run(t,[t/'front',e],stdout=out,stderr=sp.PIPE).stderr
    z,n=a.split('nodes ');assert dict(tuple(map(int,v.split(':')))for v in z.split())==expected[e] and int(n)=={1:7550549,3:709921}[e]
    print('front',e,int(n),flush=True);run(t,[sys.executable,'-IBu',src/'orbits.py',e,t])
  print('ordered pair orbits',sym(),flush=True)
  E=[7]*24+[14];L=[[E[i]*(i==j)-C[i][j]for j in range(25)]for i in range(25)]
  assert all(sum(L[i][k]*L[k][j]*(14//E[k]) for k in range(25))==28*L[i][j] for i in range(25)for j in range(25)) and sum(L[i][i]*(14//E[i])for i in range(25))==28*9
  for a,b,c in itertools.combinations(range(25),3):
   i,j,k=L[a][a],L[b][b],L[c][c];u,v,w=L[a][b],L[a][c],L[b][c];assert i*j*k+2*u*v*w-i*w*w-j*v*v-k*u*u>0
  def exe(name,*args):
   with (t/'C25.txt').open()as f:return run(t,[t/name,*args],stdin=f,stdout=sp.PIPE).stdout.strip()
  a=exe('compnull',3);assert a=='comp3 2300 zeros 0\nrank 2101 of 2300\ncoloops 252 of 2300';print(a,flush=True)
  rem=[set(range(24))-{i}for i in range(24)]
  for l in (t/'C25-null3.txt').read_text().splitlines():
   i,j,k=map(int,l.split());assert k==24;rem[i].remove(j);rem[j].remove(i)
  triples={tuple(sorted({i}|s))for i,s in enumerate(rem)}
  assert len(triples)==8 and all(len(v)==3 for v in triples) and len(set().union(*(set(v)for v in triples)))==24 and rem[0]=={7,18}
  with (t/'patch.log').open('w')as out:run(t,[sys.executable,'-IBu',src/'patch.py'],stdout=out,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
  for extra in (1,2):
   a=exe('small',extra);print('nonuniform',extra,a,flush=True);assert a==f'nodes 1147 tested {323604 if extra==1 else 454068} kept 0'
   a=exe('uniformfast',extra);print('equal amplitude',extra,a,flush=True);assert a=={1:'2:276/552 20:42/0 23:24/0 marked 15023928',2:'4:42/252 22:276/0 marked 88256772'}[extra]
 print('PASS: rank >=40 heavy-free ordinary cap 50; one orthogonal Fano at rank 38 cap 49.')
