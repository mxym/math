from itertools import permutations, combinations, product

def connected(A):
    reached={0}
    while True:
        n=reached | set().union(*(A[i] for i in reached))
        if n==reached:return len(n)==len(A)
        reached=n

def run():
    good=[]; total=0
    for y,z in product(range(2),repeat=2):
        for p in permutations(range(4)):
            if any((p[i]<2)==(i<2) for i in range(4)):continue
            total+=1; A=[set() for _ in range(12)]
            def edge(i,j):A[i].add(j);A[j].add(i)
            for i in range(4):
                edge(i,4+i);edge(i,8+i);edge(4+i,8+p[i])
            for w,sw in enumerate((0,y,z)):
                for i in range(2):edge(4*w+i,4*w+2+(i^sw))
            m={(i,j):2-int(j in A[i])-len(A[i]&A[j])-int(i//4==j//4) for i,j in combinations(range(12),2)}
            if not connected(A) or min(m.values())<0:continue
            good.append((y,z,''.join(map(str,p))))
            assert sum(m.values())==60
            for sig in (False,True):
                S=tuple(i for i in range(12) if ((i%4<2)^(i<4))==sig)
                assert len(S)==6 and not any(j in A[i] for i,j in combinations(S,2))
                E={(i,j) for i,j in combinations(S,2) if m[i,j]}
                assert len(E)==9 and all(m[e]==1 for e in E)
                assert all(sum(i in e for e in E)==3 for i in S)
                ts=[set(t) for t in combinations(S,3) if all(e in E for e in combinations(t,2))]
                assert len(ts)==2 and ts[0].isdisjoint(ts[1])
    assert total==16 and sorted(good)==[(0,0,'3210'),(0,1,'3210'),(1,0,'3210'),(1,1,'2301'),(1,1,'2310'),(1,1,'3201')]
    print('PASS: sixteen normalized matchings, six surviving, two triangular-prism decks in every survivor:',good)
if __name__=='__main__':run()
