"""Physical Fano-shore closure. Bits 0..6 plus, 7..13 minus, labels 1..7.
Call closure([(P0,M0),(P1,M1),...]); inputs are actual native 123 roots
orthogonal to the same F, not roots with Y.F=+/-7. Returns None for
an actual contradiction, or a frozenset of (k,P,M) at phases k*F mod 7.
The two F orientations and all roots are combined, not added independently."""
from functools import lru_cache
from itertools import combinations,product
F=(1,)*7+(-1,)*7
A=tuple(tuple(int(F[i]!=F[j] and ((i%7+1)&(j%7+1)).bit_count()%2)
              for j in range(14)) for i in range(14))
D=tuple(tuple(3 if i==j else -A[i][j] for j in range(14)) for i in range(14))
MASK=(1<<14)-1
def unpack(p,m):
    return tuple(((p>>i)&1)-((m>>i)&1) for i in range(14))
def pack(x):
    return (sum(1<<i for i,v in enumerate(x) if v==1),
            sum(1<<i for i,v in enumerate(x) if v==-1))
def valid(x):
    if any(v not in (-1,0,1) for v in x):return False
    a,b=x[:7],x[7:]
    if sum(a)!=sum(b) or sum(a) not in (-2,-1,0):return False
    cap={-2:0,-1:2,0:1}[sum(a)]
    if max(a.count(1),b.count(1))>cap:return False
    e={1:0,-1:0}
    for i,v in enumerate(x):
        if v:
            d=sum(y==v and h for y,h in zip(x,A[i]))
            if d>1:return False
            e[v]+=d
    return e[1]<=2 and e[-1]<=4
@lru_cache(None)
def moves(p,m):
    x=unpack(p,m)
    if not valid(x):return None
    out=[]
    def put(y,g,h):
        if not valid(y):return False
        out.append((g,h,*pack(y)));return True
    for n in (1,-1):
        P=[i for i,v in enumerate(x) if (v,F[i])==(1,n)]
        I=[i for i,v in enumerate(x) if (v,F[i])==(-1,n)]
        J=[i for i,v in enumerate(x) if (v,F[i])==(1,-n)]
        for i,j in combinations(P,2):
            if not put(tuple(D[i][q]+D[j][q]-x[q]-n*F[q] for q in range(14)),-1,-n):return None
        for i,j in product(I,J):
            if not A[i][j] and not put(tuple(x[q]-n*F[q]+D[i][q]-D[j][q] for q in range(14)),1,-n):return None
    for i,j in combinations([q for q,v in enumerate(x) if v==1],2):
        if A[i][j] and not put(tuple(D[i][q]+D[j][q]-x[q] for q in range(14)),-1,0):return None
    return tuple(out)
def closure(fields):
    roots=set()
    for p,m in fields:
        if p<0 or m<0 or (p|m)&~MASK or p&m:raise ValueError("overlapping/out-of-range masks")
        roots.add((0,p,m))
    seen=roots.copy();queue=list(roots)
    for k,p,m in queue:
        nxt=moves(p,m)
        if nxt is None:return None
        for g,h,pp,mm in nxt:
            z=((g*k+h)%7,pp,mm)
            if z not in seen:seen.add(z);queue.append(z)
    return frozenset(seen)
def census():
    from collections import Counter
    sh=list(product((-1,0,1),repeat=7));out=Counter();start=fail=0
    for n,c in [(-2,0),(-1,2),(0,1)]:
        rows=[r for r in sh if sum(r)==n and r.count(1)<=c]
        for a,b in product(rows,repeat=2):
            if not valid(a+b):continue
            start+=1;q=closure([pack(a+b)])
            if q is None:fail+=1;continue
            occ=Counter(k for k,_,_ in q)
            out[occ[0],occ[1]+occ[6],occ[2]+occ[5],occ[3]+occ[4]]+=1
    exp={(1,0,0,0):1730,(1,1,0,0):1218,(2,0,0,0):504,(1,2,2,2):168,(1,1,1,0):336,(1,2,0,0):168}
    assert (start,fail,out)==(12440,8316,exp),(start,fail,out)
    print('PASS',start,'starts',fail,'contradictions',start-fail,'surviving initial masks',sorted(out.items()))
def lifts(X):
    t0=(X,1,(0,)*14,0);Q=[t0];seen={(X,1):t0};need=[]
    for x,g,c,t in Q:
        op=[]
        for n in (-1,1):
            pp=[i for i in range(14) if x[i]==1 and F[i]==n]
            ii=[i for i in range(14) if x[i]==-1 and F[i]==n]
            jj=[i for i in range(14) if x[i]==1 and F[i]==-n]
            op+= [(-1,-n,i,1,j,1) for i,j in combinations(pp,2)]
            op+= [(1,-n,i,1,j,-1) for i,j in product(ii,jj) if not A[i][j]]
        op += [(-1,0,i,1,j,1) for i,j in combinations([q for q in range(14) if x[q]==1],2) if A[i][j]]
        for sg,dt,i,ci,j,cj in op:
            y=tuple(sg*x[k]+dt*F[k]+ci*D[i][k]+cj*D[j][k] for k in range(14));gg=g*sg; tt=t*sg+dt;h=tt//7;tt%=7
            cc=tuple(sg*c[k]+h*F[k]+ci*(i==k)+cj*(j==k) for k in range(14))
            z=(y,gg,cc,tt);key=(y,gg)
            if key not in seen:seen[key]=z;Q.append(z)
            elif seen[key]!=z:need.append((seen[key],z))
    return Q,need
def board(X,verbose=False):
    Q,need=lifts(X);root=list(X); cols=[];rl=[];ub=[];lb=[]; domains=[]
    for i in range(7):
        for j in range(7,14):
            n=2-A[i][j]; allow=[]
            for v in (-1,0,1):
                u=[sg*v-c[i]-c[j] for x,sg,c,t in Q]
                if max(u)<=1 and min(u)>=-1:allow.append(v)
            domains.append((i,j,n,allow))
    domains.append((14,14,15,[-1,0,1]))
    # one integer count per candidate root colour in each outside bucket
    for key,(i,j,n,al) in enumerate(domains):
        for v in al:cols.append((key,i,j,v))
    def row(r,lo,hi):rl.append(r);lb.append(lo);ub.append(hi)
    for key,(i,j,n,al) in enumerate(domains):row([int(k==key) for k,i,j,v in cols],n,n)
    # For every orbit field count six plus sites/seventeen minus, use AY and
    # the known max positive-degree, negative matching and <=2 parents on a zero.
    for x,sg,c,t in Q:
        vals=[sg*v-(c[i]+c[j] if i<14 else 0) for k,i,j,v in cols]
        for vp,tt in [(1,6),(-1,17)]:r=tt-x.count(vp);row([int(w==vp) for w in vals],r,r)
        for k in range(14):
            rr=-4*x[k]-2-sum(A[k][j]*x[j] for j in range(14))
            row([w*(k in (i,j)) for (_,i,j,v),w in zip(cols,vals)],rr,rr)
            p=sum(x[j]==1 and A[k][j] for j in range(14));m=sum(x[j]==-1 and A[k][j] for j in range(14))
            mx={1:1,0:6,-1:3}[x[k]]
            row([int(w==1 and k in (i,j)) for (_,i,j,v),w in zip(cols,vals)],0,mx-p)
            if x[k]==-1:row([int(w==-1 and k in (i,j)) for (_,i,j,v),w in zip(cols,vals)],0,1-m)
    return cols,rl,lb,ub
def ips(a,b):
    return (a&b).bit_count()%2
aut=[]
for a,b,c in product(range(1,8),repeat=3):
    p=[a*(i&1)^b*((i>>1)&1)^c*((i>>2)&1) for i in range(1,8)]
    if 0 in p:continue
    q=[next(j for j in range(1,8) if all(ips(i,z)==ips(p[i-1],j) for i in (1,2,4))) for z in range(1,8)]
    aut.extend([tuple([i-1 for i in p]+[i+6 for i in q]),tuple([i+6 for i in p]+[i-1 for i in q])])
assert len(aut)==336 and all(all(A[i][j]==A[f[i]][f[j]] for i in range(14) for j in range(14)) for f in aut)
def orbitreps():
    sh=list(product((-1,0,1),repeat=7));remaining=set()
    for n,c in [(-2,0),(-1,2),(0,1)]:
        rr=[r for r in sh if sum(r)==n and r.count(1)<=c]
        for a,b in product(rr,repeat=2):
            x=a+b
            if valid(x):remaining.add(x)
    reps=[]
    while remaining:
        x=min(remaining);cc=closure([pack(x)])
        if cc is None:
            remaining.difference_update(tuple(x[i] for i in f)for f in aut);continue
        occ=set(tuple(unpack(pp,mm)[i] for i in f) for k,pp,mm in cc for f in aut)
        assert occ<=remaining;remaining-=occ
        reps.append((x,len(occ),len(cc)))
    return reps

E_PRICE={"8256,387":[[48,2],[97,1],[100,1],[170,1],[172,1],[176,1],[180,1],[185,1],[190,1],[194,1],[202,1],[206,1],[210,1],[215,1],[220,1],[224,1]],"4160,387":[[236,1],[285,1],[295,1]],"2112,4227":[[508,1],[521,1],[527,1]],"2112,129":[[0,1],[102,1],[105,1],[140,1],[144,1],[148,1],[152,1],[156,1],[160,1]],"4160,257":[[102,1],[110,1],[114,1],[118,1],[122,1],[126,1],[130,1]]}
E_HOST={"0,387":"001002010020010020010002001010020020010010010010020020010010020020020020010100100010010020010100020010020020010010100010020020010010020010020020010960","0,1155":"001020010002010020010002010010020020010010010100020020010010020020020020010010100010010101010010020010020020010010010100020020010010020010020020010960","576,387":"0100020100200100200100020100100200200100100100100200200100100200200200201000101000100100201001000200100200200101000101000200200100102001000200201003c0","8256,1155":"00102001001101002001020010010020020001010100100200200100101102011002001001001010001020010010020010110200100100100100201101100201112013c0","4160,1155":"0120011110020100110100100200200101001010002002001010020020020020010100100100101100100100200102002001001001001011020010010110010020201003c0","2112,1155":"0010200010200102001011101011020101001001002002010010110020020020010101000100100200100100201002002010001001010020020010100110010200200103c0","64,131":"0010200100110100110100110100010200200100100100100201100100100200202000200100100100100100200101000200100200200100101001000200200100101101000202001003c0","576,1155":"0010200100110100200100110101000110200100100100100200201000100200201100200100100100100100201000100200100200200100101000100201100101002000100201100103c0","64,1027":"0100200010110100200100200100100200020100101000101010201000100200201100200100100100100100200100100201000200200100100101000200201001001100101100201003c0","516,387":"0100020100200100200100020100100200200100100100101101101001000200200202000100100100100100200101000201000200200101000101000200200100100200100200200103c0","4,131":"0010200010110100200100110010100200200100100101001102000101000200202000200100100100100100200100101100100200200100101001000200200100100200100201100103c0","4,1027":"0100200100201002001002001000120020010001011020020101011020020020100101000100100200101011001002020001000110010020020010100020100200200103c0","0,129":"0010200010200100200010111001000201100100100100100201100100100200201100201000100100100010200100100200102000200100100100102000200100101100100201010103c0","0,257":"010011010020001020010020010010020110010010010010020110010010020110020110010010001100010020010010110100020020010010100010020020010001020010020200010582","2112,257":"0100110100200100200100200100100201100100100100101101100100100202000200200100100101000100200100102000100200200100101000100201100100100201002002000100c3","64,1":"0010200100200010200100201001000200200100101000100200200100101100201100201000100100101000200101000200100200200100100100102000201001000201002000201000c3","0,0":"0100200101101000200102001000100200200100010101000110200011002000200201100100100101000100201000101100100200200101000101000200200100100201000201100100c3"}
@lru_cache(None)
def globally_bad_masks():
    result=set()
    for code in E_PRICE:
        p,m=map(int,code.split(','))
        for _,u,v in closure([(p,m)]):
            w=unpack(u,v)
            result.update(pack(tuple(w[i]for i in phi)) for phi in aut)
    assert len(result)==1176
    return frozenset(result)
def physical_closure(fields):
    fields=list(fields)
    if any(tuple(f) in globally_bad_masks() for f in fields):return None
    return closure(fields)
def verify_work():
    census()
    rp=orbitreps();assert len(rp)==22
    assert sum(n for x,n,c in rp)==4124
    eliminated=saved=0
    for x,n,c in rp:
        p,m=pack(x);key=f'{p},{m}';cols,rl,lb,ub=board(x)
        Q,need=lifts(x);assert not need
        if key in E_PRICE:
            gs=[z for v in rl for z in (v,[-a for a in v])];bs=[z for lo,hi in zip(lb,ub) for z in (hi,-lo)]
            w=E_PRICE[key]
            assert len({i for i,t in w})==len(w) and all(type(t) is int and t>0 for i,t in w)
            costs=[sum(t*gs[i][j] for i,t in w) for j in range(len(cols))]
            rhs=sum(t*bs[i] for i,t in w)
            assert min(costs)>=0 and rhs<0
            eliminated+=n;print('excluded',key,'orbit',n,'terms',len(w),'rhs',rhs)
        else:
            y=[int(v,16)for v in E_HOST[key]]
            assert len(y)==len(cols) and all(l<=sum(c*z for c,z in zip(v,y))<=u for l,u,v in zip(lb,ub,rl))
            saved+=n
            # On the actual orbit every state has at most one nonidentity operation.
            for _,u,v in closure([(p,m)]):
                x1=unpack(u,v);mvs=moves(u,v)
                assert max(x1[:7].count(1),x1[7:].count(1))<=1
                swaps=sum(g==1 for g,h,pp,mm in mvs)
                assert len(mvs)<=1 and (not swaps or sum(x1)==-2)
    assert eliminated==len(globally_bad_masks())==1176 and saved==2948
    assert set(E_PRICE)|set(E_HOST)=={f'{p},{m}'for x,n,c in rp for p,m in[pack(x)]}
    print('PASS: 22 geometrical classes -> 17 integer-feasible outer relaxations; 2948 masks; at most one move and all swaps have s=-2')
if __name__=='__main__':verify_work()
