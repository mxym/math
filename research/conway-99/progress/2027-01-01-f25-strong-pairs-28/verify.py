"""Small exact relaxation for the 25-axis deficit; Python 3.10+."""
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("assertions required")


def candidates(h):
    price = 150-4*h
    # The three short size loops already use 3a+4b+3c <= price.
    for x in range(0, price//3+1, 2):
        if 0 < x < 8:
            continue
        for c in range(x+1):
            a = x-c
            if price < 46+2*x-4*c:
                continue
            for b in range((price-3*x)//4+1):
                Z = 46-a-2*b-3*c
                if Z >= 0 and Z%4 == 0:
                    yield a,b,c,Z//4


def feasible_totals(profile, price):
    # For a vertex of deficit i, generate all possible degrees to
    # the four nonzero deficit groups, and its charge i*w.
    size = (0,)+profile
    order = [i for i in range(4,0,-1) if size[i]]
    x = size[1]+size[3]
    budget = price-3*x-4*size[2]
    lists = {}
    for i in order:
        choices = []
        bounds = [range(size[j]+1-int(i==j)) for j in range(1,5)]
        for a,b,c,z in product(*bounds):
            if a+b+c+z>14 or (a+c)%2:
                continue
            if x==8 and a+c>(0 if i%2 else 2):
                continue
            w = 1-i+(a+2*b+3*c+4*z)//2
            if 0<=i*w<=budget:
                choices.append((i*w,a,b,c,z))
        lists[i]=sorted(choices)

    sums, rows = {}, {}
    def groups(at, left):
        if at==len(order):
            if left==0:
                yield tuple((j,rows[j]) for j in order)
            return
        i = order[at]
        prev = order[:at]
        def extend(start, count, rem, total, chosen):
            if count==0:
                if total[i]%2 or any(total[j]!=sums[j][i] for j in prev):
                    return
                # Sum of degrees on either side is a necessary capacity.
                positive = sum(d[i]>0 for d in chosen)
                if any(2*d[i]>total[i] or (d[i] and d[i]>=positive) for d in chosen):
                    return
                for j in prev:
                    for d in chosen:
                        if d[j]>sum(t[i]>0 for t in rows[j]):
                            return
                    for d in rows[j]:
                        if d[i]>sum(t[j]>0 for t in chosen):
                            return
                rows[i],sums[i] = chosen,total
                yield from groups(at+1, rem)
                return
            for k in range(start, len(lists[i])):
                r = lists[i][k]
                if r[0]*count>rem:
                    break
                if any(total[j]+r[j]>sums[j][i] for j in prev):
                    continue
                yield from extend(k,count-1,rem-r[0],
                                  tuple(u+v for u,v in zip(total,r)),chosen+(r,))
        yield from extend(0,size[i],left,(0,)*5,())
    yield from groups(0,budget)


def main():
    for h in range(37,27,-1):
        profiles=list(candidates(h))
        result={p:list(feasible_totals(p,150-4*h)) for p in profiles}
        live={p:len(groups) for p,groups in result.items() if groups}
        print(h,len(profiles),live)
        if h>28:
            assert not live
        else:
            assert set(live)=={(0,1,8,5),(0,3,8,4),(2,1,6,6),(2,2,8,4)}
            assert sum(live.values())==5
            for p,count in live.items():
                for r in result[p]:
                    for i,group in r:
                        if i==3:
                            assert all(v==(0,0,0,0,1) for v in group)

    def lower(f,h):
        return 1975846+292*(comb(f,2)-h)-18600*f
    assert min(lower(f, min(comb(f,2),3*f//2)) for f in range(25))>663*2399
    assert lower(25,28)==663*2399-267
    assert lower(25,27)==663*2399+25
    print('PASS: h <= 28; no attainment claimed')


if __name__=='__main__':
    main()
