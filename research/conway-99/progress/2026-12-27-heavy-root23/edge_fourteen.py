"""No-228 actual edge with only three-square sources: two fives force the third label <=3."""
from itertools import product, combinations
from collections import Counter

P=7
def inv(A):
    n=len(A); R=[[q%P for q in a]+[int(i==j) for j in range(n)] for i,a in enumerate(A)]
    for j in range(n):
        i=next(i for i in range(j,n) if R[i][j]%P)
        R[j],R[i]=R[i],R[j]
        z=pow(R[j][j],-1,P); R[j]=[v*z%P for v in R[j]]
        for i in range(n):
            if i!=j:
                a=R[i][j];R[i]=[(v-a*w)%P for v,w in zip(R[i],R[j])]
    return [a[n:] for a in R]
from math import comb
from collections import Counter
from time import time

def cand(u,v,c):
 G=[[16 if i==j else (4 if max(i,j)<4 else [4,4,u,v][min(i,j)])for j in range(5)]for i in range(5)]
 F=inv(G); core=2**0+2**2+2**8
 vs=[];ws=[];ts=[]
 for tr in combinations(range(11),3):
  ax=[x//2 for x in tr if x<8]
  if len(set(ax))!=len(ax):continue
  t0=sum(1<<x for x in tr);k=(t0&core).bit_count()
  if k>1:continue
  aa=set(ax+([4]if k else []))
  for no in product((0,1,2),repeat=5-len(aa)):
   it=iter(no);q=tuple(4 if j in aa else next(it)for j in range(5));w=tuple(sum(F[i][j]*q[i]for i in range(5))%7 for j in range(5))
   for t in range(7):
    if (sum(x*y for x,y in zip(w,q))+c*t*t)%7!=2:continue
    vs.append(q+(t,));ws.append(w+(c*t,));ts.append(t0)
 return vs,ws,ts
def graph(vs,ws,ts):
    byv={};byt={}; cv=dict(zip(vs,ws))
    for i,(a,b)in enumerate(zip(vs,ts)):
        byv[a]=byv.get(a,0)|(1<<i)
        byt[b]=byt.get(b,0)|(1<<i)
    vp={}
    for a,w in cv.items():
        n=y=0
        for v,mask in byv.items():
            q=sum(x*z for x,z in zip(w,v))%7
            if q==4:y|=mask
            elif q in (0,1,2):n|=mask
        vp[a]=n,y
    tp={}
    for a in byt:
        n=y=0
        for b,mask in byt.items():
            k=(a&b).bit_count()
            if k==1:y|=mask
            elif k==0:n|=mask
        tp[a]=n,y
    return [(vp[a][0]&tp[b][0])|(vp[a][1]&tp[b][1])for a,b in zip(vs,ts)]

def branch(G,P,k,cnt):
    cnt[k]+=1
    if k==0:return True
    if P.bit_count()<k:return False
    # Sequential greedy proper coloring of the current real compatibility graph.
    R=P; order=[];bounds=[];col=0
    while R:
        col+=1;ind=R
        while ind:
            a=ind&-ind;i=a.bit_length()-1
            R^=a;ind&=~(a|G[i]);order.append(i);bounds.append(col)
    for j in range(len(order)-1,-1,-1):
        if bounds[j]<k:return False
        i=order[j];a=1<<i
        if branch(G,P&G[i],k-1,cnt):return True
        P^=a
    return False

def main():
    sizes=[(2331,1869),(2266,1934),(2371,1829),(2350,1850),(2379,1821),(2518,1682)]
    total=0
    for s,(u,v)in enumerate((i,j)for i in range(3)for j in range(i,3)):
        # Radical sum of G4 has mixed product 8+u+v, never zero modulo seven.
        assert (8+u+v)%7
        for p,c in enumerate((1,3)):
            vs,ws,ts=cand(u,v,c)
            assert len(vs)==sizes[s][p]
            G=graph(vs,ws,ts);cnt=Counter()
            assert not branch(G,(1<<len(G))-1,10,cnt)
            print((u,v),c,len(G),"rank-10 search nodes",sum(cnt.values()),flush=True)
            total+=sum(cnt.values())
    print("PASS: all 12 five-anchor cases, no 10 compatible additional sources, every physical edge has r<=14; total nodes =",total)
if __name__=="__main__":main()
