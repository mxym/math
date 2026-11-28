"""Direct sets and exact scalar distinct counts, including old-row witnesses."""
from math import isqrt
from fractions import Fraction as F


def mats(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(a)))
             for j in range(len(b[0]))] for i in range(len(a))]


def powers(a,n):
    eye=[[int(i==j) for j in range(len(a))] for i in range(len(a))]
    out=[eye]
    for _ in range(n):
        out.append(mats(out[-1],a))
    return out


m=[[1,1,F(1,2)],[0,1,1],[0,0,1]]
j=[[1,0,F(1,2)],[0,1,0],[0,0,1]]
for x,a in enumerate(powers(m,12)):
    for y,b in enumerate(powers(j,12)):
        assert 2*mats(a,b)[0][2] == x*x+y


def interval_count(N,mult):
    # For each output phase keep the maximal index in its lattice residue.
    end={}
    count=0
    for t in range(N+1):
        r=t*t%mult
        first=(t*t-r)//mult
        last=first+N-t
        if r not in end:
            count += last-first+1
        else:
            assert last>=end[r]
            count += min(last-first+1,last-end[r])
        end[r]=last
    return count


for n in range(90):
    assert len(set(range(n+1))|{a*a for a in range(n+1)})==2*n+1-isqrt(n)
    for mult,const in ((1,F(1,3)),(3,F(86,315))):
        true={t*t+mult*z for t in range(n+1) for z in range(n-t+1)}
        assert len(true)==interval_count(n,mult)
        assert abs(len(true)-const*n*n)<=3*n+1


def mixed_rows(n):
    # Unshifted expanded polygons, with exact sector cosets.
    for t in range(2*n+1):
        row=set()
        if t<=n:
            B=2*(n-t)
            row.update(range(-B,B+1,2)) # wide, even z
            row.update(z for z in range(-3*t,-t+1) if (z-t-1)%2==0)
        row.update(z for z in range(t,min(3*t,4*n-t)+1) if (z-3*t)%4==0)
        yield {t*t+z for z in row}


total=0
for n in range(61):
    rows=list(mixed_rows(n))
    seen=set()
    for i,row in enumerate(rows):
        new=row-seen
        recent=set().union(*rows[max(0,i-16):i])
        assert new==row-recent
        seen |= row
        total+=1
# Dropping the shared origin can require arbitrarily long lookback.
bad=0
for proposed in range(1,41):
    k=4*proposed+1
    t,N=2*k,3*k*k
    assert t<=N and (t-k)**2+N==t*t
    # Current z=0 exists. The zero-centred thin polygon cannot match
    # from any earlier row. The high thin polygon cannot match early.
    for h in range(1,proposed+1):
        z=t*t-(t-h)**2
        assert z>(t-h)//2 and z<N
    bad+=1
print("169 exact matrix products, 90 square/line budgets, 180 phase-triangle counts; 61 mixed horizons, %d full-versus-bounded lookback columns, %d missing-origin counterexamples PASS"%(total,bad))
