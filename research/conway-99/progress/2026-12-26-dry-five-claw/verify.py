from itertools import combinations,permutations,product
from collections import Counter

T=[sum(1<<v for v in a)for a in combinations(range(6),3)];P=[sum(1<<v for v in a)for a in combinations(range(6),2)];bs=int.bit_count
def roots():
 for j in range(2):
  r=7;s=56 if j==0 else 49 # 0,4,5
  G=[]
  for pm in permutations(range(6)):
   mp=lambda a:sum(1<<pm[i]for i in range(6)if a>>i&1)
   if {mp(r),mp(s)}=={r,s}:G.append([P.index(mp(a))for a in P])
  d=[6-((r>>i)&1)-((s>>i)&1)for i in range(6)]
  cap=[2-int(k&r==k)-int(k&s==k)for k in P]
  def step(v,dd):
   i=len(v)
   if i==15:
    if all(a==0 for a in dd)and all(tuple(v)<=tuple(v[k]for k in pm) for pm in G):yield v
    return
   key=P[i];a,b=[k for k in range(6)if key>>k&1]
   for z in range(min(cap[i],dd[a],dd[b])+1):
    new=dd.copy();new[a]-=z;new[b]-=z
    if any(new[k]>sum(cap[j]for j in range(i+1,15)if P[j]>>k&1)for k in range(6)):continue
    yield from step(v+[z],new)
  for v in step([],d):
   M=[r,s]+[p for a,p in zip(v,P)for _ in range(a)]
   Z=[p for a,p in zip(v,P)for _ in range(2-int(p&r==p)-int(p&s==p)-a)]
   yield M,Z
def patterns(M,Z):
 ret=[]
 for a in T:
  MM=[i for i,n in enumerate(M)if bs(n&a)>=2]
  zz=[i for i,n in enumerate(Z)if n&a==n]
  if len(MM)>4 or len(zz)>3:continue
  for rest in combinations([i for i in range(17)if i not in MM],4-len(MM)):
   b=MM+list(rest)
   if sum(i<2 for i in b)!=1:continue
   if any(bs(a&M[i])<2 for i in b if i<2):continue
   mb=sum(1<<i for i in b);zb=sum(1<<i for i in zz)
   d=[sum((M[i]>>k)&1 for i in b)+sum((Z[i]>>k)&1 for i in zz)for k in range(6)]
   if any(d[i]>1 for i in range(6)if not(a>>i&1)):continue
   if any(d[i]>4 for i in range(6)if a>>i&1):continue
   deficit=sum(4-d[i]for i in range(6)if a>>i&1)
   if deficit>3-len(zz):continue # all remaining zero negatives can see <=1 of the three A
   bl=sum(1<<i for i in range(6)if not(a>>i&1)and d[i]==0)
   ret.append((a,mb,zb,bl))
 return ret

def compat(K,M,Z):
 def choose(a,b,k):
  A,X,zz,u=a;B,Y,qq,v=b
  ab=A&B; cc=X&Y; nn=zz&qq
  if bs(ab)>k or bs(cc)+bs(nn)>k:return False
  if any(ab &~n for i,n in enumerate(M)if cc>>i&1)or any(ab&~n for i,n in enumerate(Z)if nn>>i&1):return False
  if bs(u&B)>2-k or bs(v&A)>2-k or bs(u&v)>4-2*k:return False
  return True
 return [[(1 if choose(a,b,1)else 0)|(2 if choose(a,b,2) else 0)for b in K]for a in K]
def evaluate(kN):
 tt=Counter();counts=Counter();meta=[]
 for im,(m,z)in enumerate(roots()):
  K=patterns(m,z);R=compat(K,m,z)
  neigh=[sum(1<<j for j,r in enumerate(v)if r and j>i)for i,v in enumerate(R)]
  cnt=Counter()
  def walk(S,mask):
   if len(S)==kN:
    V=[K[i]for i in S];ps=list(combinations(range(kN),2));opts=[R[S[i]][S[j]]for i,j in ps]
    for hs in product(*[[k for k in (1,2)if k&t]for t in opts]):
     H={v:k for v,k in zip(ps,hs)}
     def ang(i,j):return H[tuple(sorted((i,j)))]
     def okay():
      for i,j in ps:
       for k in range(kN):
        if k==i or k==j or ang(i,j)!=1 or ang(i,k)!=2 or ang(j,k)!=2:continue
        if any(V[i][o]&V[j][o]&~V[k][o] for o in [0,1]):return False
        # double-positive-neighbor zero sites identified in source tables: if absent from V[k]'s mandatory zeroes, could be an elective extra zero of F_k; do not subtract absent without real constraints.
      return True
     if okay():cnt[tuple(hs)]+=1
    return
   while mask.bit_count()>=kN-len(S):
    jj=mask&-mask;mask-=jj;i=jj.bit_length()-1
    walk(S+[i],mask&neigh[i])
  walk([],(1<<len(K))-1);tt.update(cnt);meta.append((len(K),sum(cnt.values()),len(cnt)))
 return meta,tt

def main():
 charts=list(roots());assert len(charts)==62
 for n,expected in [(4,{(1,1,2,1,2,2):16,(2,2,2,1,1,1):16,(2,)*6:18}),(5,{(2,)*10:6}),(6,{(2,)*15:1}),(7,{})]:
  meta,table=evaluate(n);assert all(len(set(patterns(m,z)))==len(patterns(m,z))for m,z in charts)
  assert table==expected,table
  print(n,'dry patterns:',sum(table.values()),dict(table))
 print('PASS: four form a heavy claw or K4; five and six force complete heavy; seven impossible')
if __name__=='__main__':main()
