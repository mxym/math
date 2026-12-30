from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import good
from model import *
from itertools import combinations_with_replacement
def pieces(t,q):
 G=[sum(1<<j for j in range(8)if i!=j and sum(v for m,v in q.items()if m>>i&m>>j&1)==1)for i in range(8)]
 aut=[p for p in permutations(range(8))if all(q.get(permask(m,p))==v for m,v in q.items())];seen=set()
 for i,j in permutations(range(8),2):
  if(i,j)in seen:continue
  seen|={(p[i],p[j])for p in aut};o=[i,j]+[a for a in range(8)if a not in(i,j)];p=[o.index(a)for a in range(8)]
  yield [permask(G[i],p)for i in o],[permask(s,p)for s in good(t)]
def count(A,B):
 a,x=A;b,y=B
 if (a[0]^b[0])&2:return 0
 row=[[v>>2 for v in y if v&3==a[i]&3]for i in range(2,8)]
 col=[[v>>2 for v in x if v&3==b[i]&3]for i in range(2,8)]
 def fill(k,C):
  if k==6:return 1
  total=0
  for mask in row[k]:
   d=[[g for g in c if (g>>k^mask>>j)&1==0]for j,c in enumerate(C)]
   if all(d):total+=fill(k+1,d)
  return total
 return fill(0,col)
def main():
 T=profiles();P={k:list(pieces(k,T[k]))for k in ['B','C','K1']};c=[sum(count(a,b)for a in P[s]for b in P[t])for s,t in combinations_with_replacement(P,2)]
 assert list(map(len,P.values()))==[2,3,3]and c==[2,0,0,0,0,127]
 print('PASS ordered two-label roots 2/3/3; compatible singleton diagrams BB/BC/BK1/CC/CK1/K1K1:',c)
if __name__=='__main__':main()
