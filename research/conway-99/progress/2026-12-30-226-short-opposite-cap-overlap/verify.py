from itertools import combinations_with_replacement as cw
def c(n): return n*(n-1)//2
def mcost(n,s,lower=0):
    return min(sum(c(x-1) for x in v) for v in cw(range(lower,s+1),n) if sum(v)==s)
cand=[(a,b,r) for a in range(5) for b in range(a,5) for r in range(3) if a+b+r==9]
assert cand==[(3,4,2),(4,4,1)]
assert mcost(4,10)==2 and 2*mcost(4,10)>2
a,b,_=cand[0]
# Compute needed sum over the zero tips of a wing directly from the root square, rather than substituting the simplified formula.
def rootsum(a,marked):return 22-(6-a)-4-2-4*(5-a)-marked
assert (rootsum(a,0),rootsum(b,1))==(5,9)
assert 2*c(8)-3-2*c(3)==47 and 8*14-12==100 and 47-100+62==9
assert mcost(3,10)==5 and mcost(4,10)==2 and 9-5-2==2
print('s11 opposite caps: initial (3,4,2), (4,4,1); one-overlap two-wing deficit >=4>2; residual eight-blind moments 100/47 and orbits of size 3+4 use >=7 of 9.')
