"""Verify all integral prices by minimizing over actual integer neighbor counts."""
from itertools import combinations
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('keep assertions enabled')


def hcap(f):
    if f<2:return 0
    for h in range(min(4*f,f*f//4),-1,-1):
        q,r=divmod(2*h,f)
        if f*comb(q,2)+q*r<=2*(comb(f,2)-h):return h
    raise AssertionError


def check(j,f,v):
    assert all(type(x)==int for x in v)
    assert min(v[3],v[11])>=0
    assert f>=3
    gap=[]
    for e in range(j):
        q,r=divmod(2*e,j)
        paths=j*comb(q,2)+q*r
        independent=max(0,comb(j,3)-(j-2)*e+paths)
        rhs=[99,22*j,8*comb(j,2)-7*e,-3*independent,14*f,15*f,2*f*j,
             14*f,0,15*f,comb(f,2),hcap(f)]
        gap.append(-sum(x*y for x,y in zip(v[:12],rhs,strict=True)))
    assert min(gap)>0
    for dt,dtw,dw,h in [(2,6,6,0),(4,4,4,0),(8,4,10,1)]:
        assert (v[10]+h*v[11]
                >=dt*v[7]+dtw*v[8]+dw*v[9])
    # The remaining rows have zero right side.
    alpha=v[12:13+j]
    beta=v[13+j:14+2*j]
    edges=[(i,l) for i,l in combinations(range(j+1),2) if i+l<=j]
    gamma=dict(zip(edges,v[14+2*j:],strict=True))
    num=0
    for m in range(j+1):
        target=4*(j-m)
        for t in range(min(f,7)+1):
            for w in range(1 if m>0 else f-t+1):
                center=[1,m,comb(m,2),-comb(m,3),t,w,m*t,t*t,t*w,w*w]
                a=sum(x*y for x,y in zip(v[:10],center,strict=True))
                a-=(2*f+2*t-2*w)*alpha[m]+3*(f-t-w)*beta[m]
                cost=[t*alpha[i]+w*beta[i]+gamma.get((m,i),0)-gamma.get((i,m),0)
                      for i in range(j-m+1)]
                # Minimum over lists of 14 eligible neighbor multiplicities
                # of the prescribed sum. Prefix sums can only increase.
                dp={0:0}
                for _ in range(14):
                    nd={}
                    for s,z in dp.items():
                        for i,c in enumerate(cost):
                            if i+s>target:break
                            if i+s not in nd or nd[i+s]>z+c:nd[i+s]=z+c
                    dp=nd
                assert dp[target]+a>=0,(j,f,m,t,w)
                num+=1
    print(j,f,'center states',num,'forest rows',j,'least strict gap',min(gap))
    return num


improved={3:18,4:12,5:11,6:9,7:8,10:6}
proof=json.loads(Path(__file__).with_name('prices.json').read_text())
assert [(j,f) for j,f,v in proof]==[(j,c+1)for j,c in improved.items()]
print('states',sum(check(*row)for row in proof))
print('PASS six strengthened F bounds')

def cd(a,b):
    return -(-a//b)

def profiles(d):
    if d==0:
        yield 0,0
        return
    for r in range(min(43,d-1)+1):
        for q in range(int(r>0),min(d-r,r)+1):
            s=d-r-q
            room=44-r
            if 16*s>room*(s+15):continue
            Z=comb(r-q+2,2)+q-1 if q else 0
            lower=cd(128*s*s-room*(128*s+4*comb(s,2)),12*room)
            yield Z,max(0,lower)

assert 70*15<2*18600 and 70*2<12906
# For D<=138, the joint active-star bound alone may also be used;
# here we keep all values in one and the same finite computation.
def minprice(f,absent=False):
    pair=comb(f,2)-(0 if absent else hcap(f))
    candidates=[]
    for d in range(142):
        i=max(0,2*cd(189950-13620*(141-d),6550))
        S=124*d-14454-2*i
        b=min(max(bmin,S-z-3*f) for z,bmin in bins[d])
        v=12906*i+76022*(141-d)+70*(b+pair)+29806*(54-f)
        candidates.append((v,d,i,b))
    return min(candidates)
bins={d:list(profiles(d)) for d in range(142)}
assert all(bins.values())
general=[minprice(f)for f in range(45)]
first=[minprice(f,True)for f in range(9)]
def bill(j,table,mx):
    return 13929579*j-6954955+min(table[:mx+1])[0]
allcaps={1:44,2:35,**improved,9:7}
firstcaps={1:8,2:6,3:4,5:3,10:2}
endT=[(j,allcaps[j],cd(bill(j,general,allcaps[j]),6508))for j in sorted(allcaps)]
endN=[(j,c,cd(bill(j,first,c),86754))for j,c in firstcaps.items()]
print('J, F cap, no-018 T bound',endT)
print('J, F cap, no-026 N bound',endN)
print('J>=1, general and no-026 costs:',bill(1,general,44),bill(1,first,8))
print('global/no-026 attaining indices for J>=1:',min((v,f)for f,v in enumerate(general)),min((v,f)for f,v in enumerate(first)))
assert [t for j,f,t in endT]==[1269,3448,5663,7830,9975,12124,14269,18555,20700]
assert [n for j,f,n in endN]==[108,269,430,751,1555]
assert bill(1,general,44)==8256572 and bill(1,first,8)==9285138
assert 9285138-86754*107==2460
print('PASS both native thresholds')
