from itertools import combinations, product
from math import comb
def setups():
    keys=set()
    for k in range(3):
        for holes in combinations(product(range(6),range(2)),k):
            for e in product(range(2), repeat=2):
                opts=[]
                for p,h in product(range(2), repeat=2):
                    vals=[]
                    for i in range(2):
                        vals.extend(sorted(sum(1<<(r^p) for r in range(2) if (j,r) in holes)
                                           for j in range(3*(i^h),3*(i^h)+3)))
                    opts.append(tuple(vals)+e[::(-1 if p^h else 1)])
                keys.add(min(opts))
    return keys

def model(f):
    adj=[set() for _ in range(8)]
    def edge(x,y):
        adj[x].add(y);adj[y].add(x)
    for p,h in product(range(2), repeat=2):
        c=4+2*p+h;edge(p,h+2);edge(p,c);edge(h+2,c)
    for k,(i,j) in enumerate(((4,7),(5,6))):
        if f[6+k]:edge(i,j)
    b=[[1,1,-int(i>=3),-int(i<3)]+[-1+int(h!=i//3 and bool(f[i]>>p&1)) for p,h in product(range(2), repeat=2)] for i in range(6)]
    D=lambda S:[3*(i in S)-len(adj[i]&set(S)) for i in range(8)]
    p,h={0,1},{2,3};q=p|h
    G=D(q); dp=D(p);dh=D(h)
    x=[sum(y[j] for y in b)-3*dp[j]-dh[j]+1 for j in range(8)]
    y=[a-z for a,z in zip(G,x)]
    holes=sum(1+z for v in b for z in v[4:]);assert holes<=2
    assert G==[1]*4+[-2]*4 and y[:4]==[1,1,0,0]
    assert sum(-1-z for z in y[4:])==holes
    if min(y)<-2:return None
    doubles=[j for j,z in enumerate(y) if z==-2]
    if len(doubles)>1:return None
    if doubles:
        s,=doubles;assert s in range(4,8)
        z=[v+w for v,w in zip(y,D({s}))]
        if min(z)<-1:return None
        a,=p-adj[s]; assert a not in adj[s] and {a,s}=={j for j,v in enumerate(z) if v==1}
        assert len(q&adj[s])==2
        wrong=D((q-{a})|{s})
        assert max(wrong)==2
    return holes
def check():
    assert 4*23+2*(4*(-5)+2*2)==60
    assert 7*2+2*4==22 and 60-2*22+25==41 and 22-25==-3
    assert 41+23+2*(-21+6)<44 and 41+23-2*(14+6)<28
    assert 41+23+2*(-14+6)==48 and (48-44)//2==2
    assert {(-3+2+7*i) for i in [0,1]}=={-1,6}
    assert 14-4-8==2 and comb(4,2)==6
    # Explicit Gram calculation: six b's, P, h0, h1.
    a=[[0]*9 for _ in range(9)]
    for i,j in product(range(6),repeat=2):a[i][j]=37 if i==j else 18
    for i in range(6):
        a[i][6]=a[6][i]=26
        for h in range(2):a[i][7+h]=a[7+h][i]=6 if h==i//3 else -1
    a[6][6]=50
    for h in (7,8):a[6][h]=a[h][6]=-10;a[h][h]=23
    a[7][8]=a[8][7]=2
    vs=[]
    for h in (0,1):
        for i,j in combinations(range(3*h,3*h+3),2):
            v=[0]*9;v[i]=v[j]=1;v[6]=v[7+h]=-1
            vs.append(v)
    for i,j in product(range(6),repeat=2):
        g=sum(vs[i][x]*a[x][y]*vs[j][y] for x,y in product(range(9),repeat=2))
        assert g==(35 if i==j else 16 if i//3==j//3 else 4)
    starts=setups()
    keep=[model(f) for f in starts]
    assert len(starts)==24 and keep.count(0)==3 and keep.count(1)==2 and keep.count(2)==0
    print('PASS 24 cap orbits to 3+2, field charges/norms, unique paid square, 36 receipt Gram entries')
if __name__=='__main__':check()
