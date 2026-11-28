"""Exact covariance and conditional-centering checks for quotient row laws."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def det(a):
    a=[list(map(Q,r)) for r in a]
    d=Q(1)
    for j in range(len(a)):
        k=next((i for i in range(j,len(a)) if a[i][j]),None)
        if k is None:
            return Q(0)
        if k!=j:
            a[j],a[k]=a[k],a[j]
            d=-d
        t=a[j][j]
        d*=t
        for i in range(j+1,len(a)):
            f=a[i][j]/t
            a[i]=[v-f*w for v,w in zip(a[i],a[j])]
    return d


def simplex_and_basis():
    panels=bases=0
    for k in range(2,15):
        r=k-1
        C=[[Q(int(i==j),k)-Q(1,k*k) for j in range(r)] for i in range(r)]
        assert det(C)==Q(1,k**k)
        panels+=1
        if r>1:
            for z in (-4,-2,1,3):
                # shear the first lattice basis vector; determinant unchanged.
                A=[[int(i==j)+(z if i==0 and j==1 else 0) for j in range(r)]
                   for i in range(r)]
                D=[[sum(A[i][a]*C[a][b]*A[j][b] for a in range(r) for b in range(r))
                    for j in range(r)] for i in range(r)]
                assert det(D)==det(C)
                bases+=1
    return panels,bases


def mixed_period_variance():
    # Intrinsic scalar supports {0,2} and {0,3}, each periodic by itself.
    sizes=(2,3,2,1)
    n=sum(sizes)
    s=(0,2,0,3)
    u=(Q(6,5),)*2+(Q(1),)*2
    v=sum(Q(m,n)*(x-y)**2 for m,x,y in zip(sizes,s,u))
    assert v>0
    trials=0
    for tau in (Q(1,2),Q(1,3),Q(4,5),Q(1,17)):
        rows=[[(i,comb(k,i)*tau**i*(1-tau)**(k-i)) for i in range(k+1)]
              for k in sizes]
        sums=[Q(0),Q(0),Q(0)]
        for entries in product(*rows):
            t=[i for i,w in entries]
            prob=Q(1)
            for i,z in entries:
                prob*=z
            E=sum(i*(x-y) for i,x,y in zip(t,s,u))
            F=sum((i-tau*m)*(x-y) for i,m,x,y in zip(t,sizes,s,u))
            assert E==F
            sums=[a+b*prob for a,b in zip(sums,(1,E,E*E))]
            trials+=1
        assert sums==[1,0,n*tau*(1-tau)*v]
    for q in range(2,41):
        common=[i for i in range(q) if i*2%q==0 and i*3%q==0]
        assert common==[0]
    assert (Q(2**2,4)+Q(3**2,4))/2==Q(13,8)
    return trials,39


def overlap_center():
    groups=(
        ((0,2,5), (6,8,9), ((5,1,0),(1,6,1),(0,1,8))),
        ((0,3,6), (7,5,8), ((5,1,1),(1,3,1),(1,1,6))),
    )
    checked=0
    panels=[]
    for vals,N,M in groups:
        assert [sum(row) for row in M]==list(N)
        assert [sum(col) for col in zip(*M)]==list(N)
        m0=Q(sum(n*a for n,a in zip(N,vals)),sum(N))
        mu=[Q(sum(n*a for n,a in zip(row,vals)),z) for row,z in zip(M,N)]
        for K in product(*(range(0,1+a) for a in N)):
            raw=sum(k*m for k,m in zip(K,mu))-sum(K)*m0
            alt=sum((k-Q(sum(K)*z,sum(N)))*(y-m0) for k,z,y in zip(K,N,mu))
            assert raw==alt
            checked+=1
    return len(groups),checked



def selective_centering():
    # Three height classes; the exceptional positions include two true class changes
    # from rows 0 and 2 into row 1. Their selected horizontal sum need not be in 6Z.
    from collections import Counter
    from itertools import combinations

    alphabet=((0,0),(12,0),(1,1),(19,1),(0,2),(12,2))
    x=alphabet*3
    y=list(x)
    for cycle in ((0,2,1),(4,8,5)):
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            y[i]=x[j]
    assert Counter(x)==Counter(y)
    E=[i for i in range(len(x)) if x[i][1]!=y[i][1]]
    G=[i for i in range(len(x)) if i not in E]
    coords={a:Q(a[0]-(a[1]==1),6) for a in alphabet}
    nx=Counter(x[i] for i in G)
    ny=Counter(y[i] for i in G)
    assert min(nx.values())>0 and min(ny.values())>0 and nx!=ny
    totC={c:sum(nx[a] for a in alphabet if a[1]==c) for c in range(3)}
    assert all(totC[c]==sum(ny[a] for a in alphabet if a[1]==c) for c in totC)
    ux={c:sum(nx[a]*coords[a] for a in alphabet if a[1]==c)/totC[c] for c in totC}
    uy={c:sum(ny[a]*coords[a] for a in alphabet if a[1]==c)/totC[c] for c in totC}
    w={a:sum(coords[y[i]] for i in G if x[i]==a)/nx[a] for a in alphabet}
    d={i:(y[i][0]-x[i][0],y[i][1]-x[i][1]) for i in E}
    assert sum(totC[c]*(ux[c]-uy[c]) for c in totC)==Q(sum(d[i][0] for i in E),6)!=0
    tau=Q(3,17)
    all_rows=nonzero_missing=outside=0
    for k in range(4):
        for row in combinations(range(len(x)),k):
            K=Counter(x[i] for i in row if i not in E)
            D={a:K[a]-tau*nx[a] for a in alphabet}
            KC={c:sum(K[a] for a in alphabet if a[1]==c) for c in totC}
            sh=[sum(d[i][u] for i in row if i in E) for u in range(2)]
            z=sum(K[a]*coords[a] for a in alphabet)-Q(sh[0],6)
            target_delta=z-sum(K[a]*w[a] for a in alphabet)
            planted=sum(D[a]*(coords[a]-ux[a[1]]) for a in alphabet)
            scatter=sum((KC[c]-tau*totC[c])*(ux[c]-uy[c]) for c in totC)
            overlap=sum((K[a]-Q(KC[a[1]]*nx[a],totC[a[1]]))*(w[a]-uy[a[1]]) for a in alphabet)
            noise=sum((int(i in row)-tau)*Q(d[i][0],6) for i in E)
            assert target_delta==planted+scatter-overlap-noise
            all_rows+=1
            outside+=bool(sh[1])
            nonzero_missing+=not sh[1] and bool(sh[0]%6)
    assert outside>0 and nonzero_missing>0
    return all_rows,outside,nonzero_missing


def tied_and_missing():
    from collections import Counter
    from math import gcd

    a,b=(0,1,2),(0,1,4)
    assert gcd(*(i-j for i in a for j in a))==gcd(*(i-j for i in b for j in b))==1
    variance=lambda s: sum((z-Q(sum(s),len(s)))**2 for z in s)/len(s)
    v,w=variance(a),variance(b)
    assert (v,w,v*w)==(Q(2,3),Q(26,9),Q(52,27))
    grid=list(product(a,b))
    count=0
    for h,k in {(i-u,j-vv) for i,j in grid for u,vv in grid if i!=u and j!=vv}:
        blocks=Counter(k*i-h*j for i,j in grid)
        assert max(blocks.values())<=3 and min(blocks.values())==1
        count+=1
    nvals=0
    for n in range(3,202,2):
        raw=Q(n-1,n)
        binary=variance((0,1))
        assert raw/binary==4-Q(4,n)
        nvals+=1
    return count,nvals

if __name__ == "__main__":
    print("simplex covariances / unimodular shears:", *simplex_and_basis())
    print("mixed-period row variances / common annihilator panels:", *mixed_period_variance())
    print("fixed-marginal overlap tables / centering identities:", *overlap_center())
    print("selective row centering / off-flat / in-flat off-lattice:", *selective_centering())
    print("strict oblique slopes / vanishing-mass variance panels:", *tied_and_missing())
