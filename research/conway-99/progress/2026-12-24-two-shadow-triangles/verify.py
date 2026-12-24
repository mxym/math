"""Exact local checks in the two-triangle shadow theorem; no package or data inputs."""
from itertools import product, combinations

def tail(H):
    # (number of adjacent positive/negative nonblind stations, adjacent +/- blinds).
    # Norm and lambda permit more constraints; keep only the ones used in the proof.
    for m,n,b,c in product(range(5),range(5),range(2),range(2)):
        if m-n+b-c!=H:continue
        if c and m>1 or b and n>1:continue # all opposite nonblinds see that blind
        yield b-c,m-n,m*c+n*b
def forest(edges):
    parents=list(range(6))
    def r(i):
        while i!=parents[i]:i=parents[i]
        return i
    for u,v in edges:
        a,b=r(u),r(v)
        if a==b:return False
        parents[a]=b
    return True
def check():
    for H in (-1,0,1):
        T=list(tail(H))
        for a,d,p in T:
            assert d==H-a and (H*a>=0 if H else p>=a*a)
        for A in product(T,repeat=3):
            assert sum(t[2]for t in A)+2*sum(x[1]*y[1]for x,y in combinations(A,2))>=0
        for (a,d,p),(aa,dd,pp)in product(T,repeat=2):
            assert p+pp+2*a*aa>=0
            if H:
                assert (-2*H)*(d+dd)+d*dd==-3+H*(a+aa)+a*aa
            else:
                for eps in(-1,1):assert (-4*eps)*(d+dd)+d*dd==4*eps*(a+aa)+a*aa
    opts=[]
    for mask in range(16):
        xy=[(i,j)for i,j in product(range(2),repeat=2)if mask>>(2*i+j)&1]
        if any(sum(a==i for a,b in xy)==sum(b==j for a,b in xy)==1 for i,j in xy):continue
        opts.append(xy)
    hits=0;lo=4
    for xy3 in product(opts,repeat=3):
        edges=[(2*i+a,2*j+b)for (i,j),xy in zip(combinations(range(3),2),xy3)for a,b in xy]
        if not forest(edges):continue
        value=sum((-1)**(a+b)for a,b in edges);lo=min(value,lo);hits+=1
    assert lo==-1
    # RHS of sum_O (P+2K) after removing the two known site groups.
    # sum terms written in basis (constant, sum I, sum J, V).
    fullK=(-24,1,1,0);cubicK=(72,0,0,0);tailsK=(-72,1,8,1)
    ext=tuple(i-j-k for i,j,k in zip(fullK,cubicK,tailsK))
    assert ext==(-24,0,-7,-1)
    assert 24+2*ext[0]+2*ext[2]*lo==-10
    print("All outside-tail, inside-tail, forest and signed two-step checks PASS;",hits,"blind forests; lower signed blind total",lo)
if __name__=="__main__":check()

