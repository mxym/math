"""Selected rank-42 no-Fano M48/Y8, t=0. Integer cancellation and signed shell floors only."""
from collections import Counter, defaultdict
from itertools import product, combinations
def words(domain,budget):
    def build(w,k):
        if len(w)==8:
            yield tuple(w),k
            return
        for x in domain:
            k1=k+(x<0)
            if k1<=budget:
                yield from build(w+[x],k1)
    return build([],0)
def vertices(w,s):
    q=tuple(w[i]+w[i-s] for i in range(8))
    return q,tuple(q[i]-q[i+4] for i in range(4))
def three_allowed(a,b,c,d):
    A=[[0]*8 for _ in range(8)]
    for i in range(8):
        A[i][i]=35
        for s,l,off in ((1,a[i],17),(2,b[i],11),(3,c[i],19),(4,d[i%4],15)):
            j=(i+s)%8
            A[i][j]=A[j][i]=off+7*l
    for i,j,k in combinations(range(8),3):
        for r,s in product((-1,1),repeat=2):
            q=3*(1+r+s)
            t=(q+4)//9
            ar=abs(q-9*t)
            n=105+2*(r*A[i][j]+s*A[i][k]+r*s*A[j][k])-22*t*q+99*t*t
            if (ar==0 and (n<0 or 0<n<14 or n in (14,16,18,20,24))) or (ar==3 and (n<33 or n in (33,37))):
                return False
    return True
def run(B=3):
    ax=[[] for _ in range(B+1)]
    cx=[[] for _ in range(B+1)]
    bx=[defaultdict(list) for _ in range(B+1)]
    for a,k in words((-2,-1,0,1),B):
        az,ad=vertices(a,1); ax[k].append((a,az,ad))
    for b,k in words((-1,0,1),B):
        bz,bd=vertices(b,2); bx[k][bd].append((b,bz))
    for c,k in words((-2,-1,0),B):
        cz,cd=vertices(c,3); cx[k].append((c,cz,cd))
    hist=Counter(); scan=valid=quad=0
    for ka,la in enumerate(ax):
        for a,az,ad in la:
            for kc in range(B-ka+1):
                for c,cz,cd in cx[kc]:
                    kd=tuple(ad[i]+cd[i] for i in range(4))
                    q=tuple(az[i]+cz[i] for i in range(4))
                    for kb in range(B-ka-kc+1):
                        for b,bz in bx[kb].get(kd,()):
                            scan+=1
                            d=tuple(q[i]-bz[i] for i in range(4))
                            if min(d)<-2 or max(d)>1:continue
                            Z=ka+kb+kc+sum(x in (-1,0) for x in d)
                            if Z>B:continue
                            valid+=1
                            if any(a[i]+a[(i+1)%8]+a[(i+2)%8]+c[i]-b[i]-b[(i+1)%8]>1 for i in range(8)):continue
                            quad+=1
                            if three_allowed(a,b,c,d):hist[Z,d.count(1)]+=1
    assert (scan,valid,quad)==(308744,7217,4311)
    assert hist=={(0,0):1,(2,0):46,(2,1):8,(2,2):24,(3,0):312,(3,1):128,(3,2):8}
    assert all(D<=Z for Z,D in hist)
    print('EXACT',scan,valid,quad,sum(hist.values()),sorted(hist.items()))
if __name__=='__main__':run()
