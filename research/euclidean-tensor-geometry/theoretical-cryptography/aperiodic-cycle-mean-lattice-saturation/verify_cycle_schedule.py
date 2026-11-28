"""An independent exact time-dependent support and cycle-rounding check."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

# q=0, two active cycles: (0,1,0) and (2,3,2); the second requires
# entering from q and returning, so connector error is nonzero.
edges=((0,0,0,0),(0,1,2,0),(1,0,0,0),(0,2,0,0),(2,0,0,0),
       (2,3,0,2),(3,2,0,0))
cycle_edges=((0,), (1,2), (5,6))
means=((0,0),(1,0),(0,1))


def lines(w):
    x,y,s,t=w
    return tuple((x*a+y*b,s*a+t*b) for a,b in means)


def best_segments(w, lo=Q(0), hi=Q(1)):
    f=lines(w)
    cuts={lo,hi}
    for (v,s),(w,t) in combinations(f,2):
        if s!=t:
            p=Q(w-v,s-t)
            if lo<p<hi:
                cuts.add(p)
    cuts=sorted(cuts)
    ans=[]
    for l,r in zip(cuts,cuts[1:]):
        i=max(range(len(f)),key=lambda i:f[i][0]+f[i][1]*(l+r)/2)
        if ans and ans[-1][2]==i:
            ans[-1]=(ans[-1][0],r,i)
        else:
            ans.append((l,r,i))
    return ans


def exact_support(w):
    out=0
    f=lines(w)
    for l,r,i in best_segments(w):
        a,b=f[i]
        out+=a*(r-l)+b*(r*r-l*l)/2
    return out


def finite_support(w,n,dest):
    # Exact scalar DP on actual graph paths at their specified times.
    old={0:0}
    x,y,s,t=w
    for j in range(n):
        new={}
        for u,v,a,b in edges:
            if u not in old:
                continue
            val=old[u]+n*(x*a+y*b)+j*(s*a+t*b)
            if v not in new or val>new[v]:
                new[v]=val
        old=new
    return Q(old[dest],n*n)


def loop_for_cycle(i,length):
    opts=cycle_edges[i]
    connectors=(3,4) if i==2 and length>=2 else ()
    if i==2 and not connectors:
        return [0]*length
    n,r=divmod(length-len(connectors),len(opts))
    if connectors:
        return [connectors[0]]+list(opts)*n+[connectors[1]]+[0]*r
    return list(opts)*n+[0]*r


def schedule_error(segs,n,r1,r2):
    assert segs[0][0]==Q(r1,n) and segs[-1][1]==Q(r2,n)
    target=[Q(0)]*4
    word=[]
    for l,r,i in segs:
        a,b=means[i]
        term=[n*(r-l)*a,n*(r-l)*b,n*n*(r*r-l*l)*a/2,n*n*(r*r-l*l)*b/2]
        target=[x+y for x,y in zip(target,term)]
        m=(n*r)//1-(n*l)//1
        word+=loop_for_cycle(i,m)
    assert len(word)==r2-r1
    obs=[0]*4
    state=0
    for j,edge in enumerate(word,r1):
        u,v,a,b=edges[edge]
        assert u==state
        state=v
        obs=[x+y for x,y in zip(obs,(a,b,j*a,j*b))]
    assert state==0
    errors=[abs(x-y) for x,y in zip(obs,target)]
    assert max(errors[:2])<=20
    assert max(errors[2:])<=20*n
    return errors


test_w=( -2,1,5,-4 )  # best cycle sequence 2,0,1
assert [i for _,_,i in best_segments(test_w)]==[2,0,1]
rng=Random(19419)
directions=[test_w, (1,-2,-1,3)]
directions += [tuple(rng.randrange(-8,9) for _ in range(4)) for _ in range(16)]
support_checks=schedule_checks=0
for n in (7,13,31,59):
    for w in directions:
        for dest in range(4):
            exact=finite_support(w,n,dest)
            expected=exact_support(w)
            assert abs(exact-expected)<=Q(150,n)
            support_checks+=1
        r1,r2=1,n-1
        schedule_error(best_segments(w,Q(r1,n),Q(r2,n)),n,r1,r2)
        schedule_checks+=1

# Test the linear-moment case of exact purification independently:
# a uniform relaxed weight alpha on an interval for a choice and its
# complement can be replaced by a centered subinterval of fraction alpha.
purify=0
for a,b,den,num in product((Q(0),Q(1,7)),(Q(1),Q(3,7)),(3,5,9),(0,1,2)):
    alpha=Q(num,den)
    m=(a+b)/2
    L=alpha*(b-a)
    lo,hi=m-L/2,m+L/2
    assert hi-lo==alpha*(b-a)
    assert (hi**2-lo**2)/2==alpha*(b*b-a*a)/2
    purify+=1

print(f"exact time-dependent support: {support_checks} endpoint/direction panels")
print(f"legal based cycle rounding: {schedule_checks} graded comparisons; {purify} linear-moment purifications")
