from itertools import combinations,product,permutations
from collections import Counter
def get():
 ans={};B=range(4);pairs=list(combinations(B,2))
 for k in range(5):
  vs=[int(i<k)for i in B];orb=set();hist=Counter();eBhist=Counter();surp=Counter();aux=Counter();distinct=set()
  for to in product(*[[-1]+[j for j in B if j!=i]for i in B]):
   for mask in range(64):
    N=[0]*13
    def add(x,y):N[x]|=1<<y;N[y]|=1<<x
    for i,v in enumerate(vs):
     f=9+i;b=5+i;a=1+i;add(f,0);add(f,a);add(f,b);add(b,0 if v else a)
     if to[i]>=0:add(b,1+to[i])
    vals=[]
    for l,(i,j) in enumerate(pairs):
     ed=(mask>>l)&1
     if ed:add(5+i,5+j)
     e=ed+(to[i]==j)+(to[j]==i)-(2-vs[i]-vs[j]);vals.append(e)
    if min(vals)<0:continue
    if any((N[i]&N[j]).bit_count()>2-((N[i]>>j)&1) for i,j in combinations(range(13),2)):continue
    kk=[]
    for perm in permutations(range(4)):
     if any(vs[i]!=vs[perm[i]]for i in B):continue
     ts=[-1]*4;mb=0
     for i in B:ts[perm[i]]=-1 if to[i]<0 else perm[to[i]]
     for h,(i,j)in enumerate(pairs):
      if mask>>h&1:mb|=1<<pairs.index(tuple(sorted((perm[i],perm[j]))))
     kk.append((tuple(ts),mb))
    orb.add(min(kk));hist[sum(vals)]+=1;eBhist[mask.bit_count()]+=1
    surp[(sum(vals),max(vals),sum(v<0 for v in to))]+=1
    distinct.add(tuple(vals))
    if k==2:aux[(vals[0], vals[-1], sum(vals[1:-1]),max(vals[1:-1]),sum(v<0 for v in to),mask.bit_count())]+=1
  ans[k]=(hist,eBhist,surp,distinct,aux,orb)
 return ans

if __name__=='__main__':
 data=get()
 assert [sum(data[k][0].values())for k in range(5)]==[0,0,2,48,108]
 assert [len(data[k][5])for k in range(5)]==[0,0,1,8,10]
 assert data[2][0]=={0:2}and data[3][0]=={0:6,1:24,2:18}and data[4][0]=={0:1,1:12,2:42,3:44,4:9}
 assert data[2][5]=={((2,3,3,2),12)}and data[2][1]=={2:2}and data[3][1]=={1:48}and data[4][1]=={0:108}
 for k in (2,3,4):print('phase ones',k,'labeled',sum(data[k][0].values()),'orbits',len(data[k][5]),'C-private cross-edge histogram',sorted(data[k][0].items()),'representatives',sorted(data[k][5]))
 print('PASS 0,0,1,8,10 canonical marked F-side boards; 19 total')
