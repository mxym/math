from itertools import product,combinations
from functools import lru_cache

def marks(e,w):
    ret=[(1<<(2*i)|1<<(2*i+1),1)for i in range(w)]
    return ret+[(1<<j,2)for j in range(2*w,e)]
def front(A):return sorted(a for a in A if not any(a!=b and all(k<=l for k,l in zip(a,b)) for b in A))
def budget(e,wp,wn):
    L,R=marks(e,wp),marks(e,wn);wc=wp+wn
    cand=[]
    for i,(s,_) in enumerate(L):
        for j,(t,_) in enumerate(R):
            k=s.bit_count()+t.bit_count()-2
            if k==1 and (e not in (2,3)or (e==2 and wc!=1)):continue
            if k==2 and e!=3:continue
            rect=sum(1<<(a*e+b)for a,b in product(range(e),repeat=2) if s>>a&1 and t>>b&1)
            cand.append((i,j,k,rect))
    A=set()
    # First choose a partial matching P between positive and negative internal-edge labels.
    def paths(row,used,blocked,lt,rt,n):
        if row<e:
            paths(row+1,used,blocked,lt,rt,n)
            for col in range(e):
                if not used>>col&1:paths(row+1,used|1<<col,blocked|1<<(e*row+col),lt|1<<row,rt|1<<col,n+1)
            return
        # A used K2 label loses its one actual path endpoint. For a P3 the endpoint is a
        # physical leaf, not its center; the leaf was already ineligible for a center payment.
        capsL=[c-int(c==2 and bool(lt&s)) for s,c in L]
        capsR=[c-int(c==2 and bool(rt&s)) for s,c in R]
        ll=[0]*len(L);rr=[0]*len(R);cnt=[0]*3
        def pay(idx,bad):
            if idx==len(cand):
                A.add((n,*cnt));return
            pay(idx+1,bad);i,j,k,T=cand[idx]
            if bad&T or ll[i]>=capsL[i]or rr[j]>=capsR[j]:return
            ll[i]+=1;rr[j]+=1;cnt[k]+=1
            pay(idx+1,bad|T);ll[i]-=1;rr[j]-=1;cnt[k]-=1
        pay(0,blocked)
    paths(0,0,0,0,0,0)
    return front(A)
if __name__=='__main__':
    # Products of two distinct ordinary lines with four signed agreements: if not a full square,
    # no product <=2 at rank38, and 3 is separately excluded. For total 6, exactly 2 and 4 would be needed.
    assert {(i,j) for i,j in product(range(-4,5),repeat=2) if 3 not in(i,j) and i+j==6}=={(2,4),(4,2)}
    for e in range(5):
        for wp in range(e//2+1):
            for wn in range(wp,e//2+1):
                if wp+wn>(0,0,2,2,1)[e]:continue
                z=budget(e,wp,wn)
                assert all(p<=e and p+a+2*b+4*c<=e*e for p,a,b,c in z)
                print(e,wp,wn,z)
