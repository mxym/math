from itertools import combinations,permutations,product
from functools import reduce
from collections import Counter,defaultdict
def pc(x):return bin(x).count('1')
def mask(v):return sum(1<<i for i in v)
def enc(s):return sum(x<<(len(s)*i) for i,x in enumerate(s))
def small(n):
    E=list(combinations(range(n),2));P=list(permutations(range(n)))
    done=set();res=[]
    for S in range(1<<len(E)):
        if S in done:continue
        G=[0]*n
        for k,(i,j) in enumerate(E):
            if S>>k&1:G[i]|=1<<j;G[j]|=1<<i
        res.append(tuple(G))
        for pp in P:
            done.add(mask(k for k,(i,j) in enumerate(E) if G[pp[i]]>>pp[j]&1))
    return res

from functools import lru_cache
small=lru_cache(None)(small)
def cores(case):
    # W.l.o.g. first four/last five = low/high in A, high+unique / low in B
    for a in small(4):
      for b in small(5):
        for z in ([None] if case==0 else range(4)):
          da=([3]*4 if case==0 else [4+int(i==z) for i in range(4)])
          db=([4]*5 if case==0 else [3]*5)
          A=[d-pc(v) for d,v in zip(da,a)];B=[d-pc(v) for d,v in zip(db,b)]
          if min(A+B)<0 or max(A)>5 or max(B)>4 or sum(A)!=sum(B):continue
          # reorder recursive generation by class row maxima
          R=[]
          def fill(i,cols):
            if i==4:
              if any(cols):return
              yield [a[k]|(R[k]<<4) for k in range(4)]+[(b[k]<<4)|mask(j for j in range(4) if R[j]>>k&1) for k in range(5)],z;return
            for T in combinations([j for j in range(5) if cols[j]],A[i]):
              D=[x-int(j in T) for j,x in enumerate(cols)]
              if max(D)>3-i:continue
              R.append(mask(T));yield from fill(i+1,D);R.pop()
          yield from fill(0,B)
def matrices(G,r,s,X,Y):
 n=10;k=9
 K=[bool(X>>i&1)<<9|G[i] for i in range(9)]+[Y]
 L=[mask(j for j in range(n) if K[j]>>i&1) for i in range(n)]
 w=[(q<<10)|((1<<9) if i==r else (1<<r) if i==9 else 0) for i,q in enumerate(K)]+[v|((1<<19) if i==s else (1<<(10+s)) if i==9 else 0) for i,v in enumerate(L)]
 return K,L,w
def allw():
 for case in range(2):
  for G,z in cores(case):
   if any(pc(a&b)>2 for a,b in combinations(G,2)):continue
   pairs=product(range(4,9),repeat=2) if case==0 else [(z,z)]
   for r,s in pairs:
     X,Y=(15|1<<r,15|1<<s) if case==0 else (496,496)
     K,L,W=matrices(G,r,s,X,Y)
     if any(pc(W[i]&W[j])>2-(W[i]>>j&1) for i,j in combinations(range(20),2)):continue
     yield tuple(G),r,s,X,Y,K,L,W

def main():
    counts=[];minbad=[]
    for case in (0,1):
        corecount=admissible=labelled=0;loss=99
        for G,z in cores(case):
            corecount+=1
            if any(pc(a&b)>2 for a,b in combinations(G,2)):continue
            admissible+=1
            for r,s in (product(range(4,9),repeat=2) if case==0 else [(z,z)]):
                X,Y=(15|1<<r,15|1<<s) if case==0 else (496,496)
                _,_,A=matrices(G,r,s,X,Y)
                assert all((A[i]>>j&1)==(A[j]>>i&1) for i,j in combinations(range(20),2))
                err=sum(pc(A[i]&A[j])>2-(A[i]>>j&1) for i,j in combinations(range(20),2))
                labelled+=1;loss=min(loss,err)
        counts.append((corecount,admissible,labelled));minbad.append(loss)
    assert counts==[(2848,694,17350),(8092,1346,1346)] and minbad==[2,2]
    print('PASS: two degree-sequence catalogues',counts,'minimum failed named-pair codegrees',minbad)
if __name__=='__main__':main()
