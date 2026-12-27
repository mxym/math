"""Physical midpoint-fibre finite angle certificate; Python 3 stdlib."""
from itertools import combinations,product
from collections import Counter
def small(p,q):
    if p==q==14:return {0,1,2,4}
    if p==q==16:return {0,1,2,4}
    return {0,1,3,4}
def run():
    short={14,16,20,22,24,26,28,30,32,34,36,38}
    for n in (26,28,30,32,34,36,38):
        choices=[(n-2*p,p) for p in (14,16)if p<=n//2 and n-p in short]
        triangles=Counter()
        for bits in product(choices,repeat=3): # edges 01 02 12
            w=[b[0]for b in bits];p=[b[1]for b in bits]
            for s in ((1,)if not all(w)else (-1,1)):
                for i,j,k in ((0,1,2),(0,2,1),(1,2,0)):
                    # modulus sign of the three oriented products
                    v=n-w[i]-w[j]+s*w[k]
                    if v%4 or abs(v)//4 not in small(p[i],p[j]):break
                else:triangles[tuple(sorted(p))]+=1
        print(n,choices,dict(triangles))
        assert set(triangles)=={26:set(),28:set(),30:set(),32:set(),
          34:{(14,14,14)},36:{(14,14,16)},38:{(14,14,14),(14,16,16)}}[n]
        if n<34:continue
        survives=0; edges=list(combinations(range(4),2))
        for tbl in product(choices,repeat=6):
            d=dict(zip(edges,tbl))
            if any(tuple(sorted(d[e][1]for e in combinations(v,2)))not in triangles
                   for v in combinations(range(4),3)):continue
            for ab,cd in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
                k=sum(d[tuple(sorted((i,j)))][0]for i in ab for j in cd)
                if k%4 or k//4 not in small(d[ab][1],d[cd][1]):break
            else:survives+=1
        assert not survives
    print("PASS: endpoint pair multiplicity <=1,2,3, including all three-triangle and four-line signs")
if __name__=="__main__":run()
