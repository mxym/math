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
G=[[16 if i==j else 4 for j in range(5)] for i in range(5)]
F=inv(G)
assert F==[[0 if i==j else 4 for j in range(5)] for i in range(5)]

def solve(c):
    V=[]; cov=[]
    for val in product((0,1,2,4), repeat=4):
        if val.count(4) not in (1,2): continue
        v=(4,)+val
        w=tuple(sum(F[i][j]*v[i] for i in range(5))%P for j in range(5))
        for t in range(P):
            if (sum(a*b for a,b in zip(v,w))+c*t*t)%P==16%P:
                V.append(v+(t,)); cov.append(w+(c*t,))
    n=len(V)
    H=[[sum(x*y for x,y in zip(v,w))%P for v in V] for w in cov]
    compat=[{j for j in range(i+1,n) if H[i][j]==4} for i in range(n)]
    panels=[]
    def rec(ids,can):
        if len(ids)==4:
            cnt=[sum(V[i][j]==4 for i in ids) for j in range(1,5)]
            if sorted(cnt)==[1,2,2,2]:panels.append(ids)
            return
        for i in can: rec(ids+(i,),can & compat[i])
    rec((),set(range(n)))
    ans=Counter()
    if not panels: print('square class',c,'co-pencils',0);return ans
    for B in panels:
        keys=[(i,j) for j,b in enumerate(B) for i in range(4)if V[b][1+i]==4]
        keys += [(i,-1) for i in range(4) if sum(a==i for a,b in keys)==1]
        keys += [(-1,j) for j in range(4) if sum(b==j for a,b in keys)==1]
        # Low index9 = k; the two held fivefold labels i,j never occur again.
        keys.append((-1,-1)); D=[]; L=[]
        for tr in combinations(range(10),3):
            aa=[keys[a][0]for a in tr if keys[a][0]>=0]; bb=[keys[a][1]for a in tr if keys[a][1]>=0]
            if len(set(aa))!=len(aa) or len(set(bb))!=len(bb):continue
            xopts=(4,) if 9 in tr else (0,1,2)
            for body in product((0,1,2),repeat=4-len(aa)):
                it=iter(body); x4=[4 if j in aa else next(it)for j in range(4)]
                for x0 in xopts:
                    z=(x0,*x4); w=tuple(sum(F[i][j]*z[i]for i in range(5))%P for j in range(5))
                    for t in range(7):
                        if (sum(a*b for a,b in zip(w,z))+c*t*t)%7!=2:continue
                        zz=z+(t,); ww=w+(c*t,)
                        prod=[sum(a*k for a,k in zip(ww,V[s]))%7 for s in B]
                        if any((pr!=4 if j in bb else pr not in (0,1,2))for j,pr in enumerate(prod)):continue
                        D.append((zz,ww));L.append(sum(1<<i for i in tr))
        n=len(D);N=[]
        for i,(v,w) in enumerate(D):
            g=0
            for j,(y,_)in enumerate(D):
                l=(L[i]&L[j]).bit_count()
                if l>1:continue
                q=sum(u*yy for u,yy in zip(w,y))%7
                if (q==4 if l else q in (0,1,2)):g|=1<<j
            N.append(g)
        assert n==12
        sizes=tuple(sum(all(N[a]>>b&1 for a,b in combinations(S,2))for S in combinations(range(n),k))for k in range(1,6))
        ans[sizes]+=1
    print('square class',c,'co-pencils',len(panels),'1..5 compatible further sources',dict(ans))
    return ans
assert solve(1)=={}
z=solve(3)
assert sum(z.values())==24 and len(z)==1 and all(k[3]>0 and k[4]==0 for k in z)

def mates(c):
    V=[]; cov=[]
    for v in product((0,1,2,4),repeat=5):
        if v.count(4)!=2:continue
        w=tuple(sum(F[i][j]*v[i] for i in range(5))%P for j in range(5))
        for t in range(P):
            if (sum(a*b for a,b in zip(v,w))+c*t*t)%P==16%P:
                V.append(v+(t,)); cov.append(w+(c*t,))
    n=len(V)
    H=[[sum(x*y for x,y in zip(v,w))%P for v in V] for w in cov]
    compat=[{j for j in range(i+1,n) if H[i][j]==4} for i in range(n)]
    panels=[]
    def rec(ids,can):
        if len(ids)==5:
            cnt=[sum(V[i][j]==4 for i in ids)for j in range(5)]
            if cnt==[2]*5:panels.append(ids)
            return
        for i in can:rec(ids+(i,),can & compat[i])
    rec((),set(range(n)))
    print('disjoint fivefold labels',c,n,len(panels));return n,len(panels)

assert mates(1)==(270,0) and mates(3)==(270,0)
print("PASS: any all-three-square physical edge carrying two size-five labels has at most thirteen sources; r=16 admits at most one size five.")
