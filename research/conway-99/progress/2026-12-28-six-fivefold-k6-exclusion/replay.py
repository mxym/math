"""Exact finite proof. No imports beyond Python's standard library."""
from itertools import combinations, product

def check(mult):
    edges=list(combinations(range(6),2))
    hard=[frozenset(e) for e in edges]
    def pr(a,b):
        return 3*(sum(x*y for x,y in zip(a,b))-sum(a)*sum(b))%7
    menus=[]
    for e in hard[5:]:
        options=[(4,) if e & k else (0,1,2,4,5) for k in hard[:5]]
        # Inside the anchored star the available soft labels are distinct.
        menus.append([(b,t) for b in product(*options) if b.count(4)<=3
                      for t in range(7) if (pr(b,b)+mult*t*t)%7==2])
    table={}; common={}
    for i,j in combinations(range(10),2):
        p=[[ (pr(a,b)+mult*t*u)%7 for b,u in menus[j]] for a,t in menus[i]]
        table[5+i,5+j]=p; table[5+j,5+i]=tuple(zip(*p))
        choices=(4,) if hard[i+5]&hard[j+5] else (0,1,2,4,5)
        for s,v,m in [(i,j,p),(j,i,zip(*p))]:
            common[s,v]=[sum(1<<k for k,z in enumerate(row) if z in choices) for row in m]
    choices={}; nodes=empty=marks=0
    def good():
        labelled=list(range(5))+[5+i for i in choices]
        def dot(i,j):
            if j<i:return dot(j,i)
            if j<5:return 4
            if i<5:return menus[j-5][choices[j-5]][0][i]
            return table[i,j][choices[i-5]][choices[j-5]]
        # +4 on a pair with disjoint hard labels forces both soft labels to exist and equal.
        cls=[[i] for i in labelled]
        for i,j in combinations(labelled,2):
            if hard[i]&hard[j] or dot(i,j)!=4:continue
            c=next(c for c in cls if i in c)
            b=next(b for b in cls if j in b)
            if c is b:continue
            if any(hard[k]&hard[l] or dot(k,l) not in (2,4) for k in c for l in b):
                return False
            c.extend(b);cls.remove(b)
        return True
    def visit(allowed):
        nonlocal nodes,empty,marks
        nodes+=1
        if not allowed:
            empty+=1
            return
        i=min(allowed,key=lambda j:allowed[j].bit_count()); m=allowed[i]
        while m:
            p=m&-m; m-=p; k=p.bit_length()-1
            nxt={j:a&common[i,j][k] for j,a in allowed.items() if i!=j}
            if 0 in nxt.values():continue
            choices[i]=k
            if good():visit(nxt)
            else:marks+=1
            del choices[i]
    visit({i:(1<<len(mm))-1 for i,mm in enumerate(menus)})
    return tuple(map(len,menus)),nodes,marks,empty

def main():
    from itertools import combinations_with_replacement
    vals={}; observed=[]
    for n in range(1,16):
        for seq in combinations_with_replacement(range(4),n):
            if sum(seq)!=30:continue
            pairs=sum(k*(k-1)//2 for k in seq)
            if pairs<=15:observed.append(seq)
    assert observed==[(2,)*15]
    for c,s in [(1,77),(3,147)]:
        sizes,nodes,mismatch,remaining=check(c)
        print('rank one coefficient',c,'column sizes',sizes,'nodes',nodes,'incompatible classes',mismatch,'complete',remaining)
        assert sizes==(s,)*10 and remaining==0
    print('PASS: no marked K6 of fifteen pair supports, irrespective of the remaining labels.')
if __name__=='__main__':main()
