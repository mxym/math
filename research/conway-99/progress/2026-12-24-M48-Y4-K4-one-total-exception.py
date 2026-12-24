"""Integer certificate for the unique possible exceptional host on the four-high 339 axis."""
from itertools import product, combinations
from collections import Counter

pairs = list(combinations(range(4), 2))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def low_shapes():
    # Fix the l small old partners first. This is relabelling, not symmetry of a graph.
    ans = set()
    for h, l, p in product((0, 2), range(5), range(2)):
        for S in product(range(4), repeat=4):
            i = p + sum(S)
            if 54 - 7*(2*l+i+p) != -2:
                continue
            o = i + (4 if h == 0 else -3)
            if not 0 <= o <= 22-i:
                continue
            for Q in product(range(2), repeat=6):
                X = tuple((1 if a < l else 8) - i + S[a] -
                          sum(q for q, uv in zip(Q, pairs) if a in uv)
                          for a in range(4))
                if min(X) < 0 or max(X) > 9:
                    continue
                if any(not 3 <= i-S[a]-S[b]+q <= 4
                       for q, (a,b) in zip(Q,pairs) if a >= l and b >= l):
                    continue
                z = 22-i-o-sum(X)-sum(Q)
                if 0 <= z <= 20 and (not p or z <= 12):
                    ans.add((h,l,p,i,o,z,tuple(sorted(S)),tuple(sorted(X)),sum(Q)))
    return sorted(ans)

def gram(e, a=0):
    # Field axes: 1, f, c0..c3, d_p, 12 d_S, 6 d_X, c_D.
    # D is the hypothetical p-containing low with unique large old partner a.
    sites = [("p",tuple())] + [("S",(j,k)) for j in range(4) for k in range(3)] + [("X",pr) for pr in pairs]
    masks = [set(range(4)) if b == "p" else set(range(4))-{q[0]} if b=="S" else set(q) for b,q in sites]
    charges = [-9,1,2,2,2,2]+[1]*len(sites)+[2]
    M = [[0]*len(charges) for _ in charges]
    def put(i,j,n):
        M[i][j] = M[j][i] = n
    for j,t in enumerate(charges): put(0,j,-11*t)
    put(1,1,37)
    for j in range(4):
        put(1,2+j,-10)
        for k in range(j,4): put(2+j,2+k,22 if j==k else 8)
        put(2+j,25,8 if j==a else 1)
    put(1,25,4); put(25,25,22)
    for v,(t,uv) in enumerate(sites):
        put(1,v+6,2+7*(t!="X"))
        for j in range(4): put(2+j,v+6,4-7*(j in masks[v]))
        put(v+6,25,4-7*(t=="p"))
        for w in range(v,len(sites)):
            if v==w: k=23
            elif masks[v] & masks[w]: k=2
            else:
                assert t==sites[w][0]=="X"
                uu=uv if 0 in uv else sites[w][1]
                k=-5 if e>>(uu[1]-1)&1 else 2
            put(v+6,w+6,k)
    # 12*(c_D - alpha.F).
    y = [21,3]+[-6 if j==a else 18 for j in range(4)]+[12]+[10 if j==a else 2 for j in range(4) for _ in range(3)]+[-2 if a in uv else 4 for uv in pairs]+[12]
    assert len(y) == 26
    return dot(y,[dot(row,y) for row in M])

def main():
    rows = low_shapes()
    print("Necessary low profiles (h,l,p,i,o,z,sorted I cells,sorted X cells,nDouble):")
    for r in rows: print(r)
    ss = set((h,l,p,i) for h,l,p,i,*_ in rows)
    assert ss == {(0,3,1,1),(0,4,0,0),(2,0,0,8)}
    assert [r for r in rows if r[0]==2] == [(2,0,0,8,5,1,(2,2,2,2),(2,2,2,2),0)]
    assert [r for r in rows if r[2]==1] == [(0,3,1,1,5,9,(0,0,0,0),(0,0,0,7),0)]
    print("Squared norms over the 8 opposite-edge masks:",[gram(e) for e in range(8)])
    for a,e in product(range(4),range(8)):
        assert gram(e,a)==-378+112*e.bit_count()<0
    print("PASS: 32 integer negative squares; all-large low needs four near seats, supply at most 1+2; unit low and high cannot intersect.")

if __name__ == '__main__':
    main()