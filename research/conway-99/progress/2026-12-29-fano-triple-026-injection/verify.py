"""Rank-free exact proof of uniqueness of a normalized 026 from a negative one-heavy Fano triple."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations,product,permutations
import subprocess,sys,hashlib,os
if not __debug__:raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent
parent=range(3)
Ms=[]
for cells in combinations(range(9),4):
 M=tuple(tuple(int(3*i+j in cells)for j in parent)for i in parent)
 if list(map(sum,M))==list(map(sum,zip(*M)))==[2,1,1]:Ms.append(M)
assert len(Ms)==5
perm=((0,1,2),(0,2,1))
def orbit(M):
 return {tuple(tuple(M[p[i]][q[j]] for j in parent)for i in parent)for p in perm for q in perm}
def nTargets(M):
 S={(0,1,2),(3,4,5)}
 for g,B in enumerate((M,list(zip(*M)))):
  for i,j in combinations(parent,2):
   for l in parent:
    if int(i==1)+B[i][l]+B[j][l]==1:S.add(tuple(sorted((3*g+i,3*g+j,3*(1-g)+l))))
 return len(S)//2
assert [nTargets(M)for M in Ms]==[6,6,6,6,9]
assert orbit(Ms[0])==set(Ms[:4]) and orbit(Ms[4])=={Ms[4]}
def line(M,id):
 sites=[[[],[]]for k in range(6)]
 for t in range(2):
  c=t*13
  for i,j in product(parent,repeat=2):
   for _ in range(1+M[i][j]):sites[i][t].append(c);sites[j+3][t].append(c);c+=1
  assert c==13*(t+1)
 for g in range(2):
  c=26+8*g
  for i,j,n in [(0,1,1),(0,2,1),(1,2,2)]:
   for t in range(2):
    for _ in range(n):sites[3*g+i][t].append(c);sites[3*g+j][1-t].append(c);c+=1
  assert c==34+8*g
 assert all(len(a)==7 for s in sites for a in s)
 return str(id)+' '+' '.join(str(x)for s in sites for a in s for x in a)+'\n'
rows=[line(m,i)for i,m in enumerate(Ms)]
assert hashlib.sha256(''.join(rows).encode()).hexdigest()=='f77eff5cdd2c59b6fef25a23b1471e35f76c658ea3d4b9fccb73019d39da9ea0'
with TemporaryDirectory()as td:
 exe=Path(td)/'replay';subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3','-UNDEBUG',str(P/'replay.cpp'),'-o',str(exe)],check=True)
 out=subprocess.run([str(exe)],input=rows[0]+rows[4],text=True,stdout=subprocess.PIPE,check=True).stdout
 print(out.rstrip(),flush=True);lines=out.splitlines();assert len(lines)==2
 for label,row in zip((0,4),lines):
  fs=row.split();assert len(fs)==15 and fs[:2]==[str(label),'daughters']
  assert sorted(map(int,fs[2:8]))==[18,288,288,288,288,288] and fs[8]=='dfs'and fs[10]=='0'and fs[11]=='prices'and fs[13]=='mingap'
  used,checked=map(int,fs[12].split('/'))
  if label==0:assert used==checked==0 and int(fs[9])==25939
  else:assert used>0 and int(fs[14])>0
 print('PASS five cross matrices, two physical orbits, zero full compatible completions. Every negative one-heavy Fano triple has its own genuine 026.')
