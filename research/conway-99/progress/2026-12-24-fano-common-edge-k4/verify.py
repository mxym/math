from itertools import permutations, combinations, product
V=list(permutations(range(4),2))
def neigh(i,j):
    k,l=sorted(set(range(4))-{i,j})
    return {(i,k),(i,l),(k,l),(l,k)}
assert all((y in neigh(*x))==(x in neigh(*y))for x in V for y in V)
for a in range(4):
    other=set(range(4))-{a}
    for i,j in permutations(other,2):
        b,=other-{i,j}
        assert neigh(i,j)&neigh(j,i)=={(a,b),(b,a)}
        assert neigh(i,j)&neigh(b,j)=={(i,a),(b,a)}
    for bits in product((0,1),repeat=3):
        assert bits.count(0)>1 or bits.count(1)>1
def choices(i):
    others=set(range(4))-{i}
    groups=[((a,b),(b,a)) for a,b in combinations(sorted(others),2)]
    out=[]
    for bits in product((0,1),repeat=3):
        match={}
        for k in range(3):
            l=(k+1)%3; u=groups[k][bits[k]];v=groups[l][1-bits[l]]
            if u[0]==v[0]:break
            j,=others-{u[0],v[0]}; match[i,j]={u,v}
        else:out.append(match)
    return out
S=[choices(i)for i in range(4)];assert list(map(len,S))==[4]*4
counts=[0,0]
for b in product(*S):
    m={k:v for t in b for k,v in t.items()}
    admiss=all(len(m[x]&m[y])+len(neigh(*x)&neigh(*y))<=2 for x,y in combinations(V,2))
    counts[admiss]+=1
assert counts==[256,0],counts
print('four-site signed geometry, 256 matchings and no surviving 12-negative cover: PASS')