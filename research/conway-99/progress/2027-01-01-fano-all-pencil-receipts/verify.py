"""Finite arithmetic checks of the all-subset Fano incidence injection."""
from itertools import product, combinations
from math import comb

def tables():
    cnt=[]
    for k in range(6):
        pairs=list(combinations(range(k),2))
        c=0
        for entries in product((1,2,4),repeat=len(pairs)):
            g=dict(zip(pairs,entries))
            if any(g[i,j]==g[i,l]==g[j,l]==4 for i,j,l in combinations(range(k),3)):continue
            if any(sum((g[min(i,j),max(i,j)]//2) for j in range(k) if i!=j)>4 for i in range(k)):continue
            b=entries.count(2);t=entries.count(4);dt=b+2*t
            # Tip multiplicities are 0,1,2. Ignore impossible signatures.
            u=14-4*k+dt;s=4*k-2*dt
            if min(u,s)<0:continue
            assert u+s+dt==14 and s+2*dt==4*k
            farpos=6*k-2*t
            neg=u+farpos;pos=dt+3*k
            assert (neg,pos)==(14+2*k+b,3*k+b+2*t)
            assert pos-neg-2*t+3-k==-11
            cost=23+14*k+2*sum(entries)-14*k
            assert cost==23+k*(k-1)+2*b+6*t==pos+neg+4*t+(3-k)**2
            c+=1
        cnt.append(c)
    return cnt

def pools():
    ans=[]
    for n in (6,7,8):
        tips=[sum(1<<i for i in a) for a in combinations(range(n),4)]
        ps=[(x|y,x&y) for x,y in combinations(tips,2) if (x&y).bit_count()==2]
        # Compress by the used/saturated masks: this tests all pairs up to
        # permutations of the sites of the first pair, not of the graph.
        u,d=ps[0];saturated=0
        for v,e in ps:
            if (d&v) or (e&u):continue  # otherwise an edge already has ≥3 uses
            assert n==8 and u|v==255
            assert (d|e|(u&v))==255  # every used edge doubled
            saturated+=1
        assert all(mask.bit_count()==6 and dbl.bit_count()==2 and dbl&~mask==0 for mask,dbl in ps)
        ans.append((n,len(ps),saturated))
    return ans

def main():
    if not __debug__:raise RuntimeError('enable assertions')
    ws=[{25,27},{29,31,33,35},{39,41,43,45,47}]
    for i,S in enumerate(ws,2):
        assert S=={23+i*(i-1)+2*b for b in range(max(0,4*i-14),comb(i,2)+1)}
    assert all(S.isdisjoint(T) for S,T in combinations(ws,2))
    assert endpoint(0)==2094 and endpoint(40)==2221
    print('PASS tables',tables(),'tip profiles',pools(),'weak',ws,'endpoint lower bounds',2094,2221)

def endpoint(lower):
    best=10**9
    for z in range(16):
     for d in range((75-5*z)//4+1):
      for c in range((75-5*z-4*d)//3+1):
       for b in range((75-5*z-4*d-3*c)//2+1):
        a=75-5*z-4*d-3*c-2*b
        L=28*b+78*c+138*d+208*z-492-14*lower
        if L<0:continue
        H=9 if z else 6 if d else 3 if c else 0
        if H and 3*H+9>14+2*c+5*d+8*z-(H-1)+L//2:continue
        actual=sum(n*(1<<(5-i))for i,n in enumerate((99-a-b-c-d-z,a,b,c,d,z)))
        assert actual==1968+8*b+20*c+34*d+49*z
        best=min(best,actual)
    return best

if __name__=='__main__':main()
