"""All 5196 single support boards, no third-party modules or pair search."""
import hashlib,sys
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,combinations,product
from pathlib import Path
def read(p,h):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h
 return [list(map(int,l.split()))for l in b.splitlines()]
def mat(k,d,part):
 c=part[k];M=[0]*22
 for i,j in [(0,1),(2,3),(11,12),(13,14)]:
  M[i]|=1<<j;M[j]|=1<<i
 for i,j in product(range(11),repeat=2):
  p=((c[j]>>i)if i<4 else(c[11+i-4]>>j)if j<4 else(d[i-4]>>(j-4)))&1
  if p:M[i]|=1<<(11+j);M[11+j]|=1<<i
 return M
def shape(rows,order,B):
 return tuple(sorted(sum(((rows[b]>>i)&1)<<j for j,i in enumerate(order))for b in B))
def calc(inp):
 raw=read(inp/'block22.in','e1cf53c4c5aee4070642ecb77ebad759d277c51661a007b22410c0550baa7482');assert raw[0]==[147]
 part={k:c for k,*c in raw[1:]};boards=read(inp/'boards.txt','e306f4096ca9bbc8aedca7fc68054c6162c98079baf6b24862884d3c3faa8801');assert len(boards)==5196
 cnt=Counter();yes=Counter();opp=defaultdict(set)
 for idx,(k,*bits)in enumerate(boards):
  M=mat(k,bits,part)
  for fl in range(2):
   if fl:M=M[11:]+M[:11];M=[(u>>11)|((u&2047)<<11)for u in M]
   for side,shift in product(range(2),range(2)):
    a=2*side;b=a+1;c=2-2*side+shift;i=c^1;A=(1<<a)|(1<<b)|(1<<c)
    if any((M[s]&A).bit_count()!=1 for s in range(11,15)):continue
    if M[11]&A==M[12]&A or M[13]&A==M[14]&A:continue
    for y in range(15,22):
     if M[y]>>c&1 or not M[y]>>i&1:continue
     ya=(M[y]&A).bit_count()
     if ya>1:continue
     opt=1-ya;B=[j for j in range(15,22)if j!=y];BG=sum(1<<j for j in B)
     dg=[(M[t]&BG).bit_count()for t in(a,b,c)]
     h=[3-s for s in dg]
     if sum(dg)!=10+opt or h[2]!=-1 or min(h)<-1 or max(h)>1 or h.count(1)>1-opt:continue
     if any(h[j]==1 and not (M[y]>>t&1)for j,t in enumerate((a,b,c))):continue
     X=[r for r in range(11)if r not in {a,b,c}]
     # If opt=1, the single v-neighbor in X is not a q-matching endpoint and also sees y.
     possible=False
     for landing in ([u for u in X if u>=4 and M[y]>>u&1]if opt else [-1]):
      heights=[(M[u]&BG).bit_count()+int(u==landing)for u in X]
      if min(heights)>=1 and max(heights)<=2 and sum(heights)==14 and all(z>=(M[u]&A).bit_count()for z,u in zip(heights,X)):possible=True;break
     if not possible:continue
     cols=min(shape(M,(a,b,c),B),shape(M,(b,a,c),B))
     key=(opt,cols);cnt[key]+=1
     cp=[u for u in B if (M[u]&A)==1<<c]
     if len(cp)==1:
      if M[cp[0]]>>i&1:yes[key]+=1
      else:opp[key].add(idx)
 return cnt,yes,opp
if __name__=='__main__':
 c,y,o=calc(Path(sys.argv[1]))
 expected={(0,(0,3,5,5,6,6)):375,(0,(1,1,4,5,6,7)):315,(0,(1,2,4,5,6,7)):907,(0,(1,3,4,5,5,6)):131,(0,(1,3,4,5,6,6)):567,(1,(1,3,5,5,6,6)):576}
 possible=set()
 for hs in combinations_with_replacement(range(8),6):
  deg=[sum(v>>j&1 for v in hs)for j in range(3)]
  if deg[2]!=4 or sorted(deg[:2]) not in ([3,3],[2,4],[3,4]):continue
  if sum(v&3==3 for v in hs)!=1 or sum(v&5==5 for v in hs)>2 or sum(v&6==6 for v in hs)>2:continue
  other=tuple(sorted((v&4)|((v&2)>>1)|((v&1)<<1) for v in hs));possible.add((int(sum(deg)==11),min(hs,other)))
 assert possible==set(expected) and dict(c)==expected
 killed=[(0,(1,1,4,5,6,7)),(0,(1,3,4,5,5,6)),(0,(1,3,4,5,6,6))]
 for k,n in sorted(c.items()):print(k,'templates',n,'with required fork edge at a unique c-only B site',y[k])
 assert all(y[k]==c[k] for k in killed) and y[0,(1,2,4,5,6,7)]==770
 assert not o[killed[0]] and not o[killed[1]] and not o[killed[2]]
 print('PASS complete one-board scan, 5196 x both orientations: 6 true nine-site shapes -> 3; H=+1 in A impossible.')
