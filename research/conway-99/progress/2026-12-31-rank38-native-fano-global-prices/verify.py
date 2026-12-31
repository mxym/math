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
        if f*comb(q,2)+q*r<=3*(comb(f,2)-h):return h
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


caps={1:44,2:35,3:20,4:13,5:12,6:10,7:9,8:8,9:7,12:6}
proof=json.loads(Path(__file__).with_name('prices.json').read_text())
assert [(j,f) for j,f,v in proof]==[(j,c+1) for j,c in caps.items()]
states=sum(check(*row) for row in proof)
assert states==1648 and sum(caps)==57
print('PASS F caps:',caps)

# Apply the previously published original-221 stock inequality.
assert 76022*3275>12906*13620
assert 58*3275==189950
assert 13864256+65323==13929579
def cost(j,f):
    return 13929579*j-6954955+12906*58+29806*(54-f)
def ceildiv(x,y):return -(-x//y)
no018=[ceildiv(cost(j,f),6508) for j,f in caps.items()]
assert no018==[1233,3415,5624,7796,9941,12091,14236,16381,18525,24951]
print('PASS no 018, T:',no018)
k={1:8,2:6,3:4,4:4,5:3,6:3,7:3,8:3,9:3,10:2,12:2}
no026=[ceildiv(cost(j,f),86754)for j,f in k.items()]
print('no 026, N:',no026)
assert no026==[105,267,428,588,749,910,1070,1231,1392,1552,1874]
assert [f for f in range(9) if 30223*44>=1460913+292*comb(f,2)-18600*f]==[8]
print('PASS both low endpoints require J=0.')
