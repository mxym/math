#!/usr/bin/env python3
"""Independent exhaustive exact cover on physical sites; compare to model counts."""
from functools import lru_cache
from itertools import product
from random import Random

def bank():
    for kind,literal in product(range(3),range(3)):
        typ=3+6*kind+2*literal
        for value,inc in product(range(2),repeat=2):
            passed=(literal==1 and value==1) or (literal==2 and value==0)
            yield ([(0,0),(1,0),(typ,0)]
                   +([(21,0)] if inc else [])
                   +([(47,0)] if not (inc or passed) else [])
                   +([(23,0)] if value and kind!=0 else [])
                   +([(23,1)] if not value or kind==2 else []))

def clause_grid(n,F):
    ny=len(F)
    g=set()
    for y,c in enumerate(F):
        kind=0 if y==0 else (2 if y==ny-1 else 1)
        for i in range(n):
            x=26*i
            dif={0,1,3+6*kind+2*c.get(i,0)}
            if i>0: dif.add(21)
            if y>0: dif.add(23)
            g.update((x+o,y) for o in dif)
    g.update((26*i+23,ny) for i in range(n))
    return g

def exact_cover(n,F):
    cells=clause_grid(n,F)
    index={s:i for i,s in enumerate(sorted(cells))}
    at=[[] for s in cells]
    banks=list(bank())
    choices=0
    for x,y in product(range(26*n),range(len(F))):
        for Q in banks:
            pos=[(x+a,y+b) for a,b in Q]
            if not all(p in index for p in pos):continue
            mask=sum(1<<index[p] for p in pos)
            for p in pos:at[index[p]].append(mask)
            choices+=1
            assert x%26==0

    @lru_cache(None)
    def cnt(B):
        if not B:return 1
        other=B
        best=None
        while other:
            i=(other&-other).bit_length()-1
            other&=other-1
            filt=[s for s in at[i] if B&s==s]
            if not filt:return 0
            if best is None or len(filt)<len(best):best=filt
            if len(best)==1:break
        return sum(cnt(B^s) for s in best)

    return cnt((1<<len(cells))-1),choices

def expected(n,F):
    return sum(all(any(bits[i]==(flag==1) for i,flag in clause.items())
                   for clause in F)
               for bits in product(range(2),repeat=n))

def main():
    rows=[dict(enumerate(c)) for c in product((1,2),repeat=3)]
    work=[(3,F) for F in product(rows,repeat=2)]+[(3,rows)]
    rng=Random(10)
    for _ in range(20):
        n=rng.choice((4,5))
        work.append((n,[{v:rng.choice((1,2)) for v in rng.sample(range(n),3)}
                        for j in range(rng.randrange(2,6))]))
    total=0
    for n,F in work:
        got,choices=exact_cover(n,F)
        assert got==expected(n,F),(n,F,got)
        total+=choices
    assert exact_cover(3,rows)[0]==0
    print(len(work),"complete-grid fibre counts;",total,"admissible physical placements in exact covers PASS")

if __name__=="__main__":main()
