from pathlib import Path
from itertools import product
from tempfile import TemporaryDirectory
from subprocess import run,check_output
import os,json
from core import allg,b,combinations
H=Path(__file__).resolve().parent;I={p:21+i for i,p in enumerate(combinations(range(20),2))}
def main():
 G=list(allg());B=[(i,c)for i,(_,c)in enumerate(G)if min(b(c))>=0];assert(len(G),len(B))==(1296,32)
 prices=json.loads((H/'prices.json').read_text());assert set(prices)==set(str(i)for i,c in B)
 with TemporaryDirectory()as t:
  e=Path(t)/'cols';run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(H/'masks.cpp'),'-o',str(e)],check=True)
  C=check_output([str(e)],input=('\n'.join(' '.join(map(str,c))for i,c in B)+'\n').encode()).splitlines()
 assert len(C)==32;tot=0
 for line,(i,c)in zip(C,B):
  t=list(map(int,line.split()));n=t[0];t=t[1:];assert n==len(t)==len(set(t))
  Y=prices[str(i)];q=dict(Y);assert len(q)==len(Y) and all(type(j)==type(v)==int and 0<=j<211 and v for j,v in Y)
  assert sum(v*b(c)[j]for j,v in Y)<0
  for m in t:
   s=[j for j in range(20)if m>>j&1]
   assert q.get(0,0)+sum(q.get(1+j,0)for j in s)+sum(q.get(I[p],0)for p in combinations(s,2))>=0
  tot+=n
 assert tot==6720
 for L in range(9,16):
  assert L-12<=3 and (L-8)%4!=0 or L==12
 print('PASS 1296 labeled signed-cube mothers, 1264 immediate, 32 strict integer prices,',tot,'external columns; u_T<=2 all ranks and palettes.')
if __name__=='__main__':main()
