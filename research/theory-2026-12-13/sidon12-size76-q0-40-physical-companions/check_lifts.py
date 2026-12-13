from itertools import combinations
from collections import Counter
from functools import reduce
from operator import xor
Z=[x<<2 for x in range(4)]+[1+(x<<4)for x in range(4)]+[2+20*x for x in range(4)]
ker=[b for b in range(4096) if not reduce(xor,(x|64 for j,x in enumerate(Z)if b>>j&1),0)]
K=[15,240,1365^4095,819^4095,4095] # bits t0,t1

def evalbits(b):
    return sum((((a&b).bit_count()&1)<<i)for i,a in enumerate(K))
sel={}
for b in range(4096):
    sel.setdefault(evalbits(b),b)
def model(d):
    # E0→1 when d>0, E1→2 when d>1, others absorb ranks
    F=[(4,8),(1,4),(1,2)][d]
    a,b=map(sel.get,F)
    return [x+64*((a>>j)&1)+128*((b>>j)&1)for j,x in enumerate(Z)]
def spec(S,z):return sum(1-2*((x&z).bit_count()&1)for x in S)
def pairs(S):return Counter(x^y for x,y in combinations(S,2))
def rank(L):
    v={0}
    for x in L:
        if x not in v:v|={x^y for y in v}
    return len(v).bit_length()-1
assert len(ker)==32 and rank(K)==5 and all(b in ker for b in K)
P=[0,64,128,192]

def planes(A):
    return sum(x^y^u^v==0 for x,y,u,v in combinations(A,4))

def analyze(d):
    A=model(d)
    print("d",d,"A",*A)
    assert [a%64 for a in A]==Z
    assert reduce(xor,A)==0 and rank([a|256 for a in A])==9
    assert rank([reduce(xor,A[i:i+4]) for i in (0,4,8)])==d
    m=pairs(A)
    assert all(not m[x] for x in P) and max(m.values())<=2
    p=planes(A)
    assert p==[3,1,0][d] and sum(f==2 for f in m.values())==3*p
    # Actual 16 points in the common physical nine-space.
    T=P+[256+a for a in A]
    assert planes(T)==1+p and max(pairs(T).values())<=2
    assert all(abs(spec(T,t)) in (0,4,8) for t in range(1,512))
    HA=[t for t in range(1,256)if abs(spec(A,t))==8]
    assert len(HA)==12+2*p and not any(t<64 for t in HA)
    GA=[(spec(A,t)//4)%2 for t in range(256)]
    R=[GA[t]^int(t<64) for t in range(256)]
    assert sum(GA)==136-8*p and sum(GA[:64])==40
    print("planes",p,"double directions",3*p,"high",len(HA))
    # W is physically disjoint from L and from all A pair directions.
    U={x for x in range(1,256)if x%64 and x not in m}
    marks=Counter()
    first=None
    for x,y in combinations(sorted(U),2):
        z=x^y
        if not (y<z and z in U):
            continue
        for u,v in ((x,y),(x,z),(y,z)):
            # xi is the nonzero character with xi(u)=xi(v)=-1.
            I=[t for t in range(256)if (t&u).bit_count()%2 and (t&v).bit_count()%2]
            assert len(I)==64 and sum(t<64 for t in I)==16
            bias=sum(1-2*r for r in R)-2*sum(1-2*R[t] for t in I)
            assert bias%16==0
            count=2+bias//16
            h=sum(t in HA for t in I)
            b=sum(GA[t] for t in I if t<64)
            assert count*2==22+2*p-2*h-b
            marks[count]+=1
            if count<0:
                print("negative",u,v,count)
            elif first is None:
                first=(u,v,count)
    print("marks",sum(marks.values()),"histogram",sorted(marks.items()))
    print("first nonnegative u v opposite-count",*first)
    assert sum(marks.values())==[14199,12840,12174][d]

for i in range(3):
    analyze(i)
print("PASS")
