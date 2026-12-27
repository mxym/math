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


def count_cliques(G,P,k,S,visit,count):
    count[k]+=1
    if k==0: visit(S);return
    if P.bit_count()<k:return
    R=P;order=[];bound=[];col=0
    while R:
        col+=1;ind=R
        while ind:
            a=ind&-ind;i=a.bit_length()-1
            R^=a;ind&=~(a|G[i]);order.append(i);bound.append(col)
    for j in range(len(order)-1,-1,-1):
        if bound[j]<k:return
        i=order[j];a=1<<i
        count_cliques(G,P&G[i],k-1,S+[i],visit,count)
        P^=a

def main():
    totals=Counter()
    for u in range(3):
      for v in range(u,3):
       for c in (1,3):
        vs,ws,ts=cand(u,v,c);G=graph(vs,ws,ts)
        core=[[16 if i==j else (4 if max(i,j)<4 else [4,4,u,v][min(i,j)])for j in range(5)]for i in range(5)]
        board=Counter();cnt=Counter()
        def visit(S):
            labels=[4]+[int(i<8)+int(i in (0,2,8))+sum(ts[j]>>i&1 for j in S)for i in range(11)]
            P=[row+[vs[j][i]for j in S]for i,row in enumerate(core)]
            P+=[list(vs[j][:5])+[16 if j==k else sum(x*y for x,y in zip(ws[j],vs[k]))%7 for k in S]for j in S]
            assert len(P)==14 and P==[list(a)for a in zip(*P)]
            k0=sum(row.count(0)for row in P)//2; k1=sum(row.count(1)for row in P)//2
            assert all(q in (0,1,2,4,16)for row in P for q in row)
            assert sorted(labels)==[2]*3+[4]*9
            coll=2*k0+k1
            board[coll]+=1
            # Each blind site has at most two signed uses, and 112-72=40 collisions are needed.
            # Also no single source has more than eight total blind uses.
            assert (k0,k1,coll)==(6,9,21) and 112-coll==91>72
        count_cliques(G,(1<<len(G))-1,9,[],visit,cnt)
        target=({(1,2,1):16,(2,2,1):32}).get((u,v,c),0)
        assert sum(board.values())==target
        totals.update(board)
        print(u,v,c,"candidates",len(G),"9-cliques",target,"blind-pair-count histogram",dict(board),flush=True)
    assert sum(totals.values())==48
    print("PASS: all twelve cases, all 48 modular panels violate actual blind-site capacity; r<=13.",dict(totals))
if __name__=="__main__":main()
