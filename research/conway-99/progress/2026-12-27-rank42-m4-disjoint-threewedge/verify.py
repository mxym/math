from itertools import combinations,product,permutations
from collections import Counter
def orbit19():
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




def cuts(k,to,mb):
 P=range(6);arms=range(4);pairs=list(combinations(arms,2))
 F=[{0,i+1}for i in arms]
 B=[{0 if i<k else i+1}|({to[i]+1}if to[i]>=0 else set())for i in arms]
 out=[]
 for I0 in combinations(P,3):
  I=set(I0);stock=sum(len(ss)==2 and ss<=I for ss in B)
  if stock<3:continue
  for h,(i,j) in enumerate(pairs):
   if not mb>>h&1:continue
   for x,w in ((i,j),(j,i)):
    if len(B[x])==len(B[w])==2 and B[x]<=I and B[w]<=I and F[x]<=I:
     out.append((I0,x,w,stock))
 return out
if __name__=='__main__':
 ob=orbit19()
 group=sorted(ob[3][5])
 result=[(i,cuts(3,*board))for i,board in enumerate(group)if cuts(3,*board)]
 assert [k for k,c in result]==[1,5,7]
 for i,c in result:print(group[i],c)
 print('PASS: 8 distinct k=3 boards; 3 eliminated on their entire sixth-positive extension; 5 remain.')
