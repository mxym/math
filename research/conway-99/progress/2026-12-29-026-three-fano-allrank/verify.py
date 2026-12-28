from itertools import combinations, product, permutations
from pathlib import Path
from collections import Counter
import sys, tempfile, subprocess, hashlib, os
P=Path(__file__).resolve().parent
B=[[[int(i*3+j in C) for j in range(3)] for i in range(3)] for C in combinations(range(9),4)]
B=[m for m in B if list(map(sum,m))==[2,1,1] and list(map(sum,zip(*m)))==[2,1,1]]
assert len(B)==5
from itertools import permutations as perms,product
def orbit(cc,B):
 O=set()
 for pp in perms(range(3)):
  for sh in product([0,1],repeat=3):
   z=[]
   for nn in range(3):
    for mm in range(nn):
     x,y=pp[mm],pp[nn];k=max(x,y)*(max(x,y)-1)//2+min(x,y);orig=B[cc[k]]
     if x>y:orig=list(zip(*orig))
     ip=(0,2,1)if sh[mm]else(0,1,2);jp=(0,2,1)if sh[nn]else(0,1,2)
     v=[[orig[i][j]for j in jp]for i in ip];z.append(B.index(v))
   O.add(tuple(z))
 return min(O)
def planes(blocks):
 u,v,w=blocks # 01,02,12
 ans=[];L=[[m+1 for m in row]for row in u];M=[[m+1 for m in row]for row in v];N=[[m+1 for m in row]for row in w]
 def dfs(k,z):
  if k==9:ans.append(tuple(z));return
  a,b=divmod(k,3);l=L[a][b]
  from itertools import combinations_with_replacement
  for s in combinations_with_replacement(range(3),l):
   if not all(s.count(i)<=min(M[a][i],N[b][i]) for i in set(s)):continue
   for i in s:M[a][i]-=1;N[b][i]-=1
   dfs(k+1,z+[(a,b,i)for i in s])
   for i in s:M[a][i]+=1;N[b][i]+=1
 dfs(0,[]);return ans

def universe():
 sol=[]
 for cc in product(range(5),repeat=3):
  if orbit(cc,B)!=cc:continue
  T=planes([B[i] for i in cc]); assert all(len(t)==13 for t in T)
  for ip,pos in enumerate(T):
   for neg in T[:ip+1]:sol.append((cc,pos,neg))
 assert len(sol)==1132 and len({x for x,_,_ in sol})==8
 for idx,(cc,p,n) in enumerate(sol):
  fs=[([],[])for _ in range(9)]
  for side,rows in enumerate((p,n)):
   for i,row in enumerate(rows):
    for k,j in enumerate(row):fs[3*k+j][side].append(13*side+i)
  for k in range(3):
   m=26+8*k
   for i,j,t in ((0,1,1),(0,2,1),(1,2,2)):
    for sign in (0,1):
     for _ in range(t):
      fs[3*k+i][sign].append(m);fs[3*k+j][1-sign].append(m);m+=1
   assert m==34+8*k
  yield str(idx)+' '+' '.join(str(i) for f in fs for s in f for i in s)

def main():
 assert __debug__
 rows=list(universe()); inp=('\n'.join(rows)+'\n').encode()
 print('125 labelled products; eight orbits; physical mother count',len(rows),'SHA256',hashlib.sha256(inp).hexdigest(),flush=True)
 assert hashlib.sha256(inp).hexdigest()==INPUT_SHA
 if '--emit' in sys.argv:
  sys.stdout.buffer.write(inp);return
 with tempfile.TemporaryDirectory() as t:
  exe=Path(t)/'replay'
  subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17',str(P/'replay.cpp'),'-o',str(exe)],check=True)
  lines=subprocess.run([str(exe)],input=inp,capture_output=True,check=True).stdout.decode().splitlines()
 ct=Counter();depth=[]
 assert len(lines)==len(rows)
 for i,l in enumerate(lines):
  a=l.split();assert int(a[0])==i
  if a[1:]==['base-zero']:ct['initial']+=1;continue
  assert len(a)==14 and a[1]=='daughters' and a[11]=='dfs' and int(a[13])==0
  opts=[int(x) for x in a[2:11]]; nodes=int(a[12])
  if min(opts)==0:ct['no individual completion']+=1
  else:ct['simultaneous completion excluded']+=1;depth.append(nodes)
 print('PASS',dict(ct),'; last six DFS node counts',sorted(depth))
 assert ct=={'initial':854,'no individual completion':272,'simultaneous completion excluded':6}
INPUT_SHA='c50367651b7100b2712e090396ea1f67ce8d46b3b68a5d61c0fabc6e09a9ded2'
if __name__=='__main__':main()
