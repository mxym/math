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

def construct(c):
    vs=[];ws=[];ts=[]
    for trip in combinations(range(11),3):
        I=[i//2 for i in trip if i<10]
        if len(I)!=len(set(I)):continue
        for no in product((0,1,2),repeat=5-len(I)):
            it=iter(no);b=[4 if j in I else next(it) for j in range(5)]
            w=[sum(F[i][j]*b[i] for i in range(5))%7 for j in range(5)]
            for t in range(7):
                if (sum(x*y for x,y in zip(w,b))+c*t*t)%7!=2:continue
                vs.append(tuple(b+[t]));ws.append(tuple(w+[c*t]));ts.append(sum(1<<i for i in trip))
    return vs,ws,ts

def main(c):
    vs,ws,ts=construct(c);n=len(vs);wmap=dict(zip(vs,ws))
    # Mat products repeat across labeled triples.
    ips={a:{b:sum(x*y for x,y in zip(w,b))%7 for b in wmap}for a,w in wmap.items()}
    first=[i for i in range(n)if ts[i]==21]
    def compatible(i,j):
        s=(ts[i]&ts[j]).bit_count()
        if s>1:return False
        q=ips[vs[i]][vs[j]]
        return q==4 if s else q in (0,1,2)
    counts=Counter()
    for i in first:
        cand=[j for j in range(n)if compatible(i,j)]
        G=[]
        for a,j in enumerate(cand):
            G.append(sum(1<<b for b in range(a+1,len(cand))if compatible(j,cand[b])))
        def walk(k,U):
            counts[k]+=1
            while U:
                v=U&-U;u=v.bit_length()-1;U^=v
                walk(k+1,U&G[u])
        walk(1,(1<<len(cand))-1)
    print("class",c,n,"first choices",len(first),"all anchored cliques",sorted(counts.items()),flush=True)
    assert max(counts)==8 and counts[8]>0
    return counts
main(1);main(3)
