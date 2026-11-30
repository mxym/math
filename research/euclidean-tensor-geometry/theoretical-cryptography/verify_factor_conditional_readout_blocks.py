"""Exact conditional readout tensors and earlier high-label components."""
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import plan_cut,halfdot,gamma
from verify_factor_mixed_readout_chart import reflect_wires
from fractions import Fraction as F
from time import perf_counter
from verify_factor_mixed_readout_chart import gates_and_placement
import numpy as np
p=65521

def blocks(n,M,d):
    Ms,B,q,r=gates_and_placement(n,M,d)
    N=1<<(n-5);x=np.arange(N,dtype=np.int32);bits=np.arange(32,dtype=np.int32)
    u=(x>>(q[0]-5))&1;v=(x>>(r[0]-5))&1
    G=[(sum(1<<(b-5) for b in g if b>=5),sum(1<<b for b in g if b<5)) for g in B]
    lab=u|(v<<1)
    for i,(a,b) in enumerate(G):lab|=((x&a)==a)<<(i+2)
    W=np.array([[(-1)**((i&j).bit_count()&1) for j in range(32)] for i in range(32)],dtype=np.int64)
    vv=np.array([1,-1,-1,1],dtype=np.int64);P=np.outer(vv,vv);Q=[P,4*np.eye(4,dtype=np.int64)-P]
    X=np.array([[0,1],[1,0]],dtype=np.int64);C={}
    for key in sorted(set(lab.tolist())):
        V=np.kron(X,8*np.eye(16,dtype=np.int64)-np.kron(Q[key&1],Q[(key>>1)&1]))
        O=np.ones(32,dtype=np.int64)
        for j,(_,b) in enumerate(G):
            if key & (4<<j):O[(bits&b)==b]*=-1
        C[key]=W@(V*O[:,None]*O[None,:])@W
    return Ms,lab,C

def ref(a,n,G):
  A=a.reshape((2,)*n)
  for g in G:
    ids=[i for i in g if i>=5];pins=[i for i in g if i<5]
    V=[]
    for i in range(1<<len(ids)):
      x=[slice(None)]*n
      for j,w in enumerate(ids):x[n-1-w]=(i>>j)&1
      for j in pins:x[n-1-j]=1
      V.append(A[tuple(x)])
    t=np.array(V[0],dtype=np.int64,copy=True)
    for i,z in enumerate(V[1:],1):
      if i.bit_count()&1:t-=z
      else:t+=z
    c=(t*pow(1<<len(ids),-1,p)*2)%p
    for i,z in enumerate(V):
      if i.bit_count()&1:z+=c
      else:z-=c
      z%=p
  return a


COLUMNS={
 15:(31,543,9439,13855,18431,32031),
 18:(31,543,75391,110751,147391,256031,224735,82143,21)
}

def label_quotient(n,d,M,Ms,lab,C):
    K={i:np.flatnonzero(lab==i) for i in C};G=Ms[(d-4)%3]
    L=1<<(n-5);ip=pow(256,-1,p);uf=list(range(L));sizes=[1]*L;total=L
    prop=[]
    def root(i):
        while uf[i]!=i:
            uf[i]=uf[uf[i]];i=uf[i]
        return i
    def union(x,y):
        nonlocal total
        a,b=root(x),root(y)
        if a==b:return
        if sizes[a]<sizes[b]:a,b=b,a
        uf[b]=a;sizes[a]+=sizes[b];total-=1
    states=[]
    for x in COLUMNS[n]:
        a=np.zeros(1<<n,dtype=np.int64);a[x]=1
        ref(a,n,G);A=a.reshape(-1,32)
        for i,I in K.items():A[I]=((A[I]@C[i].T)*ip)%p
        ref(a,n,G)
        E=np.flatnonzero(np.any(a.reshape(-1,32)!=0,axis=1))
        if n==18:assert all(not((int(w)^(x>>5))&16) for w in E)
        for y in E:union(x>>5,int(y))
        states.append((x,len(E),total))
    # Verify the one static invariant on 18 wires independently of
    # the sampled nonzero edges. Its partners in the A triple are
    # both high wires absent from the entire conditional readout.
    if n==18:
        t,q,r=plan_cut(n,M,d);f=[t,*q[1:],*r[1:]];fixed={q[0],r[0],*f}
        order=[q[0],r[0]]+[i for g in M[(d-4)%3] for i in g if i not in fixed]+f
        assert order[n-1-9]==6
        u=next(g for g in G if 9 in g)
        x=np.arange(L,dtype=np.int32)
        assert all(w>=5 and np.array_equal(lab,lab[x^(1<<(w-5))]) for w in u if w!=9)
        assert total==2 and sorted(sizes[i] for i in range(L) if uf[i]==i)==[L//2]*2
    else:assert total==1
    return states,total

def weight(n,M,d):
    # At the earlier cut, the alternating state is K*phi. Measure
    # Z_6 in phi by an X_6 dot here. It is not the actual target readout.
    X=np.arange(1<<n,dtype=np.int32);D=[phase(X,g) for g in M]
    a=np.ones(len(X));refs=0
    for j in range(d-4):
        if j&1:refs+=sum(reflect_wires(a,n,g,lambda x:True) for g in M[j%3])
        else:a*=D[j%3]
    z=F(halfdot(a,6)*2.0**(-n));e=gamma(32*refs+4)
    E=(e*(2+e)+gamma((1<<(n+1))+2)*(1+e)**2)/2
    h=[(F(1)+z)/2,(F(1)-z)/2]
    assert min(h)-E>F(1,20)
    return [float(v) for v in h],float(E)

if __name__=='__main__':
    for n,d in [(15,16),(18,10)]:
        start=perf_counter();M=matchings(n);Ms,lab,C=blocks(n,M,d)
        assert len(C)==len(set(x.tobytes() for x in C.values()))==32
        for x in C.values():
            assert np.array_equal(x,x.T) and np.array_equal(x@x,256**2*np.eye(32,dtype=np.int64))
        W,N=label_quotient(n,d,M,Ms,lab,C)
        print(n,d,'conditional blocks',len(C),'column witnesses and components',W,N,
              'sector probabilities and error',weight(n,M,d) if n==18 else '-',
              'seconds',perf_counter()-start,flush=True)
