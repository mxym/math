from itertools import combinations
from collections import Counter
def graph(X,Y):
 return [(x<<8)|(1<<(i^1)) for i,x in enumerate(X)]+[y|(1<<(8+(i^1)))for i,y in enumerate(Y)]
def model(X,Y):
 A=graph(X,Y); S=(1,)*8+(-1,)*8; P=list(combinations(range(16),2))
 C={(i,j):2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in P}
 assert min(C.values())>=0
 idx={z:17+i for i,z in enumerate(P)};N=137;g=[5-z.bit_count()for z in A]
 b=[83]+[14-z.bit_count()for z in A]+[C[z]for z in P]+[5,5]+[(A[i].bit_count()-6)*S[i]for i in range(16)]+[1-g.count(2),1]
 cols=[]
 for w in range(5):
    for K in combinations(range(16),w):
     M=sum(1<<i for i in K);p=sum(i<8 for i in K);n=w-p;pairs=list(combinations(K,2))
     if any(C[z]==0 for z in pairs) or any((A[i]&M).bit_count()>1 for i in K):continue
     cap=sum(j==(i^1) for i,j in pairs)
     if cap>1:continue
     if w==0 and (2 in g):continue
     if w==4 and any(g[i]==2 and i not in K for i in range(16)):continue
     base=[(0,1)]+[(1+i,1)for i in K]+[(idx[z],1)for z in pairs]+([(len(b)-2,1)]if w==0 else [])+([(len(b)-1,1)]if w==4 else [])
     for t in (0,1,-1):
      if not t and (cap or max(p,n)>3):continue
      if t==1 and p or t==-1 and n:continue
      cols.append(base+([(N+int(t<0),1)]+[(N+2+i,t)for i in K]if t else []))
 cols.extend([[(len(b)-2,1)],[(len(b)-1,1)]])
 return b,cols
