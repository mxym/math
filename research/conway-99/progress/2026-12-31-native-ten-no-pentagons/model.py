from itertools import combinations_with_replacement as CR
from collections import Counter
from math import comb
def data(Q,a=5):
 H=sorted(b for b in Q if b>>a&1);E=sorted(b for b in Q if b>>a&1==0)
 R=[]
 for b in E:R.append(('b',b,Q[b]))
 for i,v in enumerate(H):
  R.append(('d',i,14*Q[v]))
  for k in range(10):
   if v>>k&1==0:R.append(('f',(i,k),4*Q[v]))
 for i,j in CR(range(len(H)),2):
  if i!=j:R.append(('p',(i,j),2*Q[H[i]]*Q[H[j]]))
  elif Q[H[i]]>1:R.append(('p',(i,i),Q[H[i]]*(Q[H[i]]-1)))
 def cols():
  for b in E:
   for s in CR([i for i,v in enumerate(H)if b&v==0],4):
    t=Counter(s)
    if all(h<=Q[H[i]]for i,h in t.items()):yield b,t
 return R,cols
def colval(k,t,b,m):
 if k=='b':return int(t==b)
 if k=='d':return m[t]
 i,j=t
 if k=='f':return m[i]*(b>>j&1)
 return comb(m[i],2) if i==j else m[i]*m[j]
