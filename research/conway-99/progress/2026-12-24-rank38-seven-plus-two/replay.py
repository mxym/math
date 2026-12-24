import sys,json,itertools
from itertools import combinations as C
def model(B,u):
 gi,ix,ji,qi,mt,S,L=B;n=len(S);G={x:y for a,b in mt for x,y in [(a,b),(b,a)]}
 labels=[(i,j)for i,j in C(range(14),2)if G[i]!=j]; lm=[1<<i|1<<j for i,j in labels];idx={s:i for i,s in enumerate(labels)}
 neg=[set(idx[tuple(sorted(v))]for v in m)for m in L];pos=[set(i for i,m in enumerate(lm)if (m&r).bit_count()==2)for r in S]
 def sign(i,f):return int(i in pos[f])-int(i in neg[f])
 def conflict(i,j):
  return any((i in pos[f]and j in pos[f])or(i in neg[f]and(j in neg[f]or (lm[j]&S[f]).bit_count()==1))or (j in neg[f]and(lm[i]&S[f]).bit_count()==1)for f in range(n))
 cols=[v for v in range(84)if v!=u and not conflict(u,v)];R=[];rs=[]
 def eq(v,b):R.extend([v,[-x for x in v]]);rs.extend([b,-b])
 a,b=labels[u]
 for t in range(14):eq([int(t in labels[v])for v in cols],2-(t in (a,b))-(G[t]in (a,b)))
 for f in range(n):
  eq([sign(v,f)for v in cols],-4*sign(u,f)+(lm[u]&S[f]).bit_count())
  if u not in pos[f]and u not in neg[f]:
   R.append([int(v in pos[f])for v in cols]);rs.append(1)
 return cols,R,rs
def margin(R,b,prices):
 c=[sum(l*R[i][j]for i,l in prices)for j in range(len(R[0]))]
 return sum(min(0,v)for v in c)-sum(l*b[i]for i,l in prices)

def verify(stream,rows):
 d={tuple(k):(u,z,m)for k,u,z,m in rows};assert len(d)==len(rows)==124
 seen=set();lo=10**9
 for line in stream:
  B=json.loads(line);k=tuple(B[:4]);assert k not in seen and k in d;seen.add(k);u,z,m=d[k];assert 0<=u<84
  c,R,b=model(B,u);assert all(0<=i<len(R)and type(l) is int and l>=0 for i,l in z)
  v=margin(R,b,z);assert v==m and v>0;lo=min(lo,v)
 assert seen==set(d)
 print("PASS",len(seen),"strict integer station prices, min",lo)
if __name__=="__main__":
 with open(sys.argv[1])as f:prices=json.load(f)
 verify(sys.stdin,prices)
