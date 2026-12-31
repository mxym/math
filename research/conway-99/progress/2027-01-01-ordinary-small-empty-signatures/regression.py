"""Independent coefficient recurrence for the counts; consumes pair capacities only."""
from functools import lru_cache
from empty import edges,rows,pairs
def count(n,h):
    ee=edges(n); row=rows(n,h)
    caps=tuple(2-int(bool(row[a]&(1<<b)))-(row[a]&row[b]).bit_count() for a,b in ee)
    groups=[]
    for mask in range(1<<n):
        if mask.bit_count()<3:continue
        if any((r&mask).bit_count()>2-int(bool((1<<a)&mask)) for a,r in enumerate(row)):continue
        footprint=tuple(i for i,p in enumerate(ee) if p in pairs(mask))
        if all(caps[i] for i in footprint):groups.append(footprint)
    # Generating product of 1+x^column+...; each residual is independently
    # filled by degree-two signatures, then singleton and empty signatures.
    @lru_cache(None)
    def coeff(i,res):
        if i==len(groups):return 1
        col=groups[i];best=0
        for t in range(1+min(res[j] for j in col)):
            best+=coeff(i+1,tuple(v-t if j in col else v for j,v in enumerate(res)))
        return best
    return coeff(0,caps)
