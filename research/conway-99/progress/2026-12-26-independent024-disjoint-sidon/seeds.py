from itertools import permutations,product,combinations
from collections import Counter
import json
R=(53,77,83,106,154,166,169,212)
A=list(R)+[sum(1<<i for i,r in enumerate(R)if r>>j&1)for j in range(8)]
assert any({sum(1<<q[j] for j in range(8) if s>>j&1) for s in A[8:]}==set(R) for q in permutations(range(8)))
def orbit():
 aut=[]
 for q in permutations(range(8)):
  rr=[sum(1<<q[j]for j in range(8)if s>>j&1)for s in R]
  if set(rr)==set(R):aut.append(tuple(R.index(s)for s in rr)+tuple(8+j for j in q))
 assert len(aut)==8;print('Aut',len(aut));d={}
 for pp in permutations(range(8),2):
  for qq in permutations(range(8,16),2):
   s=pp+qq
   if s in d:continue
   for u in aut:d[tuple(u[i]for i in s)]=s
 al=sorted(set(d.values()))
 assert len(al)==392;print('reps',len(al));return al
def marks(t):
 return tuple((A[x]>>(y%8))&1 for x in t[:2] for y in t[2:])
def main():
 al=orbit(); vals=[]; nd={}
 for t in al:
  m=marks(t);nd.setdefault(m,[]).append(t)
 print('blocks',[(m,len(v))for m,v in nd.items()]);qs=[]
 for ts in nd.values():
  for i,t in enumerate(ts):
   for s in ts[i:]:qs.append(t+s)
 assert len(qs)==5412;print('pair',len(qs));open('b4comp-boards.txt','w').write(''.join(' '.join(map(str,p))+'\n'for p in qs))
if __name__=='__main__':main()
