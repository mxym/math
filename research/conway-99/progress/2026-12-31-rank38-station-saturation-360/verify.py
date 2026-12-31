"""Exact star prices and 018/026 frontier. No solver or data files."""
from math import comb

if not __debug__:
    raise RuntimeError('assertions must be on')
caps=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)
def local(holes):
    price={}
    for k,mx in enumerate(caps):
        for m in range(1,mx+1):
            for j in range(max(0,k-7),k//2+1):
                s=min(comb(k,2)-j-m,84-2*m-comb(14-k,2)+(7-k+j),84-2*m-holes)
                if s<0:continue
                P=max(5*m*i-comb(i+1,2)*s for i in range(6))
                cost=19012*k+292*P-13133*m
                key=(m,k%2)
                if key not in price or cost<price[key]:price[key]=cost
    return price

def star_bound():
    price=local(0)
    assert min(price.values())==-37999
    assert min(local(2).values())==-36247
    two=-36247*69-37999*28
    assert two==-3565015
    # k sums to an even number. A zero star costs zero and has k=0.
    dp={(0,0,0):0}
    costs=[(m,b,int(m%2==0),p) for (m,b),p in price.items()]
    for n in range(1,100):
        nx={}
        for (r,u,h),val in dp.items():
            for m,b,e,p in costs:
                key=((r+m)%16,min(9,u+e),h^b)
                t=val+p
                if key not in nx or t<nx[key]:nx[key]=t
        dp=nx
        if n==98:one=min(dp[0,8,0],dp[0,9,0])
    none=dp[0,9,0]
    print('star lower bounds, zero-count 0,1,>=2:',none,one,two)
    assert (none,one)==(-3616988,-3621800)
    return min(none,one,two)

C=1049215+900172+292*1386+star_bound()//4
assert C==1448649

def witness(n,t,f,check_gap=True):
    p=comb(f,2)
    tau=sum(i//10 for i in range(f))
    if t<tau:return
    lo=max(0,p-(2399*t+18600*f+30223*n-C)//292)
    hi=min(p,(42*f+t-2*p)//2,(65745*t-12296*f*f+352251*f)//40302)
    for h in range(lo,hi+1):
        for a in range(max(0,2*p+2*h-42*f,p-h-16*f),min(t,p-h)+1):
            s=2*(a-f*(f-43)-2*h)
            assert s>=0
            if check_gap and 0<s<12:continue
            for d in range(min(h,(t-a)//2,t-tau)+1):
                R=2*f*(36-f)+18*a+72*d-36*h
                if R<0 or (check_gap and s==0 and R%49):continue
                yield (f,h,a,d,s,R)

def possible(n,t):
    return [f for f in range(48) if next(witness(n,t,f),None) is not None]
gap=[v for f in range(48) for v in witness(0,359,f,False)]
assert len(gap)==20 and all(f==44 and 155<=h<=157 and s<=10 for f,h,a,d,s,r in gap)
assert {r for f,h,a,d,s,r in gap if not s}=={88,160,232}
print('T=359 before the station gap:',len(gap),'tuples; F=44, S<=10')
expected=[360,348,336,324,312,300,288,276,265,253,241,229,217,205,193,
          181,170,159,148,138,128,118,108,98,89,78,69,60,51,42,
          36,31,27,23,20,16,12,9,8,6,4,2,1,0]
for n,t in enumerate(expected):
    assert possible(n,t) and (not t or not possible(n,t-1)),(n,t)
assert possible(0,360)==[43,44,45]
assert [min(t+k*n for n,t in enumerate(expected)) for k in (9,10,11,12)]==[303,328,346,360]
assert 9*44>=360
print('First T in this relaxation:',expected)
print('PASS: T+12N>=360; T+11N>=346; T+10N>=328; T+9N>=303; T=0 forces N>=43')
