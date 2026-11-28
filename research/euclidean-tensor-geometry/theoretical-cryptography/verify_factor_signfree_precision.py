"""Replay of sign-free succinct inverse hardness calculations on small trees."""
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

def instance(T,acc):
    assert T>=2 and T%2==0
    M=3*(T//2)+1
    # Breadth-first heap indices for the core, followed by selected tails.
    h=[Q(1, 2**(((i+1).bit_length()-1)//2)) for i in range((1<<(T+1))-1)]
    parent=[-1]+[(i-1)//2 for i in range(1,len(h))]
    first=(1<<T)-1
    for word in sorted(acc):
        assert 0<=word<1<<T
        tip=first+word
        for _ in range(M):
            h.append(h[tip])
            parent.append(tip)
            tip=len(parent)-1
    n=len(h)
    N=[{} for _ in range(n)]
    for v,p in enumerate(parent[1:],1):
        N[v][p]=N[p][v]=h[v]/(8*h[p])
    for i in range(n):
        N[i][i]=1-sum(w*h[j]/h[i] for j,w in N[i].items())
        assert N[i][i]>=Q(5,8)
        assert len(N[i])<=4
        assert sum(w*h[j] for j,w in N[i].items())==h[i]
        for j,w in N[i].items():
            assert w>0 and N[j][i]==w
    vol=[x*x for x in h]
    assert sum(vol)==M*(1+Q(len(acc),1<<T))
    sub=vol[:]
    for i in range(n-1,0,-1):
        p=parent[i]
        assert sub[i]<=6*(T+1)*vol[i]
        assert vol[i]*N[i][p]*h[p]/h[i]==vol[i]/8
        sub[p]+=sub[i]
    assert sub[0]==sum(vol)
    return N,parent,M

def eliminate_tree(N,parent,g):
    diag=[1-g*N[i][i] for i in range(len(N))]
    for i in range(len(N)-1,0,-1):
        p=parent[i]
        assert diag[i]>0
        diag[p]-=(g*N[i][p])**2/diag[i]
    assert diag[0]>0
    return 1/diag[0]

def dense_root(N,g):
    n=len(N)
    A=[[Q(i==j)-g*N[i].get(j,0) for j in range(n)]+[Q(i==0)] for i in range(n)]
    for k in range(n):
        d=A[k][k]
        assert d>0
        for i in range(k+1,n):
            if A[i][k]:
                m=A[i][k]/d
                for j in range(k+1,n+1):
                    A[i][j]-=m*A[k][j]
                A[i][k]=Q(0)
    sol=[Q(0)]*n
    for i in range(n-1,-1,-1):
        sol[i]=(A[i][-1]-sum(A[i][j]*sol[j] for j in range(i+1,n)))/A[i][i]
    return sol[0]

def moments(N,num):
    v=[Q(1)]+[Q(0)]*(len(N)-1)
    whole=[v[0]]
    for _ in range(num):
        v=[sum(w*v[j] for j,w in row.items()) for row in N]
        whole.append(v[0])
    return whole

def run(T,acc,do_dense=False):
    A,p,M=instance(T,acc)
    Z,z,_=instance(T,set())
    alpha=Q(len(acc),1<<T)
    delta=Q(1,1<<((32768*(T+1)**3-1).bit_length()))
    g=1-delta
    root=eliminate_tree(A,p,g)
    target=1/(1+alpha)
    G=M*delta*root
    assert target<=G<=target+144*(T+1)**2*M*delta
    assert G-target<Q(1,64)
    if alpha>=Q(2,3):
        assert G<Q(5,8)
    if alpha<=Q(1,3):
        assert G>=Q(3,4)
    if do_dense:
        assert dense_root(A,g)==root

    # This uses sparse powering, not the resolvent elimination.
    c=Q(1,8)
    j=0
    for _ in range(T):
        nxt=2*j+1
        c*=A[nxt][j]**2
        j=nxt
    m=2*T+1
    a,b=moments(A,m),moments(Z,m)
    assert a[:-1]==b[:-1] and b[-1]-a[-1]==c*len(acc)
    g=c/16
    assert g<Q(1,2)
    ra=eliminate_tree(A,p,g)
    rz=eliminate_tree(Z,z,g)
    recovered=(rz-ra)/(c*g**m)
    assert abs(recovered-len(acc))<Q(1,8)
    assert round(recovered)==len(acc)
    # Restore counts from finite-bit rounded values, not exact rationals.
    def qround(v,bits):
        return Q(round(v*(1<<bits)),1<<bits)
    scale=c*g**m
    bits=(16/scale).numerator.bit_length()+1
    assert bits<=32*(T+1)**2
    assert round((qround(rz,bits)-qround(ra,bits))/scale)==len(acc)

cases=0
for mask in range(16):
    run(2,{i for i in range(4) if (mask>>i)&1},True)
    cases+=1
r=Random(745357)
for i in range(64):
    run(4,set(r.sample(range(16),i%17)))
    cases+=1
for i in range(20):
    run(6,set(r.sample(range(64),(i*7)%65)))
    cases+=1
assert cases==100
print("PASS: 100 rational tree/precision checks; 16 independent dense inverses; exact first changed moment")
