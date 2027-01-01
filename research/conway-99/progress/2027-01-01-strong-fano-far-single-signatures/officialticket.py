"""The common 14+70 Fano board for two far ordinary tickets. Python 3.10+, no dependencies."""
from itertools import product, combinations, permutations
from collections import Counter

def ones(mask):
    while mask:
        t=mask & -mask
        yield t.bit_length()-1
        mask-=t

def core():
    # Directly use the 8-by-8 ordinary nucleus. Position 0..7 is positive.
    rows=(53,77,83,106,154,166,169,212)
    G=[set()for _ in range(16)]
    for a,A in enumerate(rows):
        for b in ones(A):
            G[a].add(b+8);G[b+8].add(a)
    # Switching shores gives an isomorphic signed nucleus.
    assert any(sorted(sum(1<<perm[u] for u in G[v])for v in range(8,16))==list(rows)
               for perm in permutations(range(8)))
    charts=set(); types=Counter()
    for i,j in combinations(range(8),2):
        if len(G[i]&G[j])!=2:continue
        T={i,j}|(G[i]&G[j])
        free=[a for a in range(16) if a not in T and G[a].isdisjoint(T)]
        for p,q in product(set(free)&set(range(8)),set(free)-set(range(8))):
            if p in G[q]:continue
            # y agrees at p,q, reverses on T and is zero on the remaining x sites.
            def color(a):
                f=1 if a<8 else -1
                g=f if a in (p,q) else -f if a in T else 0
                return 3*((a==p)-(a==q))-(p in G[a])+(q in G[a])-f-g
            R,=[a for a in range(8,16) if a!=q and color(a)]
            S,=[a for a in range(8) if a!=p and color(a)]
            assert R!=q and color(R)==1 and color(S)==-1 and S in G[R]
            assert [color(p),color(q)]==[1,-1]
            assert sum(abs(color(a))for a in range(16))==4
            up,=G[R]&T; vm,=G[S]&T
            un,={i,j}-{up}; vn,=(T-{i,j})-{vm}
            assert set(range(16))==T|{p,q,R,S}|G[p]|G[q]
            assert len(G[R]&G[q])==len(G[S]&G[p])==2
            order=({p},{S},{up},{un},G[q]&G[R],G[q]-G[R],
                   {q},{R},{vm},{vn},G[p]&G[S],G[p]-G[S])
            types[tuple(map(len,order))]+=1
            # Each of the two identical copies of a double slot may be named
            # freely. Keep all orders in both remaining two-element groups.
            for a,b in product(permutations(order[5]),permutations(order[11])):
                pos=[p,S,up,un,*sorted(order[4]),*a]
                neg=[q,R,vm,vn,*sorted(order[10]),*b]
                def matrix(P,M):
                    return tuple(sum(1<<k for k,v in enumerate(M) if v in G[u])for u in P)
                charts.add(min(matrix(pos[:4]+list(r)+pos[6:],neg[:4]+list(s)+neg[6:])
                               for r,s in product(permutations(order[4]),permutations(order[10]))))
    assert sum(types.values())==32 and len(charts)==16
    print('signed placements',types,'different charts',len(charts))
    return sorted(charts)

def adj(a,b):return (a&b).bit_count()%2
P=range(1,8)
slots=[(i,0)for i in P]+[(0,j)for j in P]
for i,j in product(P,P):slots+=[(i,j)]*(2-adj(i,j))
assert len(slots)==84
G0=[0]*84
for u,(a,b)in enumerate(slots):
    for v,(r,s)in enumerate(slots[:u]):
        if (u<14 and adj(r,b)) or (v<14<=u and (r==a or s==b)):
            G0[u]|=1<<v;G0[v]|=1<<u
assert list(map(int.bit_count,G0))==[14]*14+[2]*70
def placements(p,q):
    A=[a for a in P if adj(a,q)]; B=[b for b in P if adj(p,b)]
    R,r=sorted(set(P)-set(A)-{p})
    for S,s in permutations(set(P)-set(B)-{q}):
        for a,c in permutations(A,2):
            for b,d in permutations(B,2):
                U,V=(R,b),(a,s)
                M,L=(c,S),(r,d)
                if not all(adj(*z) for z in (U,V,M,L)):continue
                for I,J in product(combinations(A,2),combinations(B,2)):
                    Ix=[i for i in A if i not in I];Jx=[j for j in B if j not in J]
                    def indices(zs):
                        out=[]
                        for z in zs:out.append(slots.index(z)+(slots.index(z) in out))
                        return out
                    xp=indices([(p,0),(0,S),U,V,(R,q),(R,q)]+[(i,q)for i in I])
                    xm=indices([(0,q),(R,0),M,L,(p,S),(p,S)]+[(p,j)for j in J])
                    yp=indices([(p,0),(0,s),L,M,(r,q),(r,q)]+[(i,q)for i in Ix])
                    ym=indices([(0,q),(r,0),V,U,(p,s),(p,s)]+[(p,j)for j in Jx])
                    def good(row,col):
                        return all((G0[t]&bits(row)).bit_count()-(G0[t]&bits(col)).bit_count()
                             ==4*((t in col)-(t in row)) for t in range(14))
                    if good(xp,xm) and good(yp,ym):
                        assert len(set(xp+xm+yp+ym))==26
                        yield (xp,xm),(yp,ym)

def bits(L):return sum(1<<i for i in L)

def cores(fields,charts):
    for row,col in fields:
        assert len(set(row+col))==16
    def masks(A,B,m):
        g=G0[:]
        for i,u in enumerate(A):
            for j,v in enumerate(B):
                if u<14 or v<14:
                    assert m[i]>>j&1==g[u]>>v&1
                if m[i]>>j&1:
                    g[u]|=1<<v;g[v]|=1<<u
        for u in A+B:
            assert (g[u]&bits(A+B)).bit_count()==4
            if u<14:continue
            for z in range(14):
                if (G0[z]&g[u]).bit_count()+(g[u]>>z&1)>2:return None
        return g
    groups=[[g for m in charts if (g:=masks(A,B,m))]for A,B in fields]
    for X,Y in product(*groups):
        G=[u|v for u,v in zip(X,Y)]
        if all((G[u]&bits(A+B)).bit_count()==4 for A,B in fields for u in A+B):
            yield G


BR=(1<<84)-(1<<14)
ALL=(1<<84)-1
count=Counter()
class Impossible(Exception):pass
def test(F,G,M):
    free=[BR & ~(1<<i) if i>=14 else 0 for i in range(84)]
    for a,b in F:
        for i in ones(a|b):free[i]&=~(a|b)
    def search(A,U):
        count['nodes']+=1
        def fix(i,yes,no):
            nonlocal changed
            if yes&no or yes&~(A[i]|U[i]) or no&A[i]:raise Impossible
            yes&=U[i];no&=U[i]
            if yes|no:
                changed=True
                for j in ones(yes):A[j]|=1<<i
                for j in ones(yes|no):U[j]&=~(1<<i)
                U[i]&=~(yes|no);A[i]|=yes
        def lower_upper(i,Z,lo,hi):
            k=(A[i]&Z).bit_count()
            L=U[i]&Z
            if k>hi or k+L.bit_count()<lo or hi<lo:raise Impossible
            if k==hi:fix(i,0,L)
            elif k+L.bit_count()==lo:fix(i,L,0)
        try:
            changed=True
            while changed:
                changed=False
                for p,q in F:
                    H=0
                    for i in ones(ALL&~(p|q)):
                        l=max((A[i]&p).bit_count(),(A[i]&q).bit_count())
                        h=min(2,((A[i]|U[i])&p).bit_count(),((A[i]|U[i])&q).bit_count())
                        lower_upper(i,p,l,h);lower_upper(i,q,l,h)
                        if l==2:
                            fix(i,0,H)
                            H|=1<<i
                    if H.bit_count()>8:raise Impossible
                for i in ones(BR):
                    for j in ones(BR&((1<<i)-1)):
                        t=(A[i]&A[j]).bit_count()
                        s=t+(A[j]>>i&1)
                        if s>2:raise Impossible
                        if t==2:fix(j,0,1<<i)
                        if s==2:
                            fix(i,0,A[j]&~A[i]);fix(j,0,A[i]&~A[j])
                    lower_upper(i,BR,9,9)
                    for j in range(14):
                        z=2-(A[i]>>j&1)
                        lower_upper(i,G0[j],z,z)
            # Decide one free pair inside the union. No remaining pair is
            # interpreted as success of the proof: it means an undecided board.
            choices=(( (U[i]&M).bit_count(), i)for i in ones(M)if U[i]&M)
            deg,i=min(choices,default=(0,0))
            if deg:
                if U[i]&M:
                    v=1<<((U[i]&M).bit_length()-1)
                    count['splits']+=1
                    j=v.bit_length()-1
                    U[i]^=v;U[j]^=1<<i
                    if search(A[:],U[:]):return True
                    A[i]|=v;A[j]|=1<<i
                    return search(A,U)
            return True
        except Impossible:
            count['dead']+=1
            return False
    return search(G,free)

def pre(F,G,M):
    # Only necessary upper tests; every marked support has all its internal edges.
    for a,b in F:
        for i in ones(a|b):
            if (G[i]&(a|b)).bit_count()!=4:return False
        H=0
        for i in ones((M|((1<<14)-1))&~(a|b)):
            h=max((G[i]&a).bit_count(),(G[i]&b).bit_count())
            if h>2:return False
            if h==2:
                if G[i]&H:return False
                H|=1<<i
        if H.bit_count()>8:return False
    for i in ones(M):
        if G[i].bit_count()>11:return False
        for j in ones((M|((1<<14)-1))&((1<<i)-1)):
            if (G[i]&G[j]).bit_count()+(G[j]>>i&1)>2:return False
    return True

def initial(p,q,C):
    forms=list(placements(p,q));total=0;out=[]
    for fields in forms:
        F=[(bits(a),bits(b))for a,b in fields]
        M=BR&(F[0][0]|F[0][1]|F[1][0]|F[1][1])
        for G in cores(fields,C):
            total+=1
            if pre(F,G,M):out.append((F,G,M))
    assert (len(forms),total,len(out))==(32,512,128)
    print('single',p,q,len(forms),total,len(out),flush=True)
    return out

def main():
    C=core()
    A=initial(1,2,C);B=initial(2,1,C)
    for (F,G,M),(K,H,N) in product(A,B):
        V=M|N;L=F+K
        J=[x|y for x,y in zip(G,H)]
        if not pre(L,J,V):continue
        count['front']+=1
        if test(L,J,V):
            count['live']+=1
            if count['live']==1:print('LIVE',L,flush=True)
    print('pair',count)
    assert count['front']==416 and not count['live']
    assert count['dead']==count['front']+count['splits']
    assert count['nodes']==count['dead']+count['splits']
    prices()
def prices():
    best={}
    def price(f,h):
        return 1976524+292*(f*(f-1)//2-h+2*f)-18600*f
    for f in range(27):
        h=min(f*(f-1)//2,{26:13,25:28}.get(f,3*f//2))
        best[f]=price(f,h)
    for cap,x in [(26,667),(25,670),(24,673)]:
        assert min(best[f] for f in range(cap+1))==best[cap]
        assert (x-1)*2399<best[cap]<=x*2399
        print('F <=',cap,': numerator >=',best[cap],'joint >=',x,'slack',x*2399-best[cap])
    assert min(price(f,0)for f in range(9))==price(8,0)
    assert price(7,0)>61*(13*2399-964)
    assert 61*(13*2399-964)-price(8,0)==3031
    print('PASS one far ticket per Fano; if T=0, N=61: M3+A4+(8-Bn)<=10.')

if __name__=='__main__':main()

