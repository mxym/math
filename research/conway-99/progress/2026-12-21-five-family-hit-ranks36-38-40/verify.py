"""Exclusion of the 016,018,020,127,226,230,337 face at graph ranks 36,38,40. Python 3.10+, standard library."""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction

B = ((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D = ((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2)) # 7 B^{-1}
shifts = (None,(-2,0,0,0),(-2,1,0,0),(-1,1,-1,1))
pairs = list(combinations_with_replacement(range(4),2))
zero = (0,0,(0,0))

def dot(x,y): return sum(u*v for u,v in zip(x,y))
def times(b,x): return tuple(dot(row,x) for row in b)
def anti(x): return min(tuple(x),tuple((-z)%7 for z in x))

def pts(sh):
    den = 1 if sh is None else 3
    if sh is None: cos = [((0,0,0,0),1)]
    else: cos = [(tuple(j*x%3 for x in times(B,sh)),3) for j in (-1,0,1)]
    for offs,step in cos:
        # conservative bounds from (h,e_i)^2 <= 4 B_ii
        m = 4*den
        for g in product(*[range(-m+(m+o)%step,m+1,step) for o in offs]):
            h = dot(g,times(D,g))
            q = 28*den**2-h
            if q < 0: continue
            for a in ((0,3) if sh is None else (((-dot(sh,g)+4)%9-4),)):
                if a < 0: continue
                n,r = divmod(9*q+11*a*a*den**2,9*den**2)
                if r or n<11*a or (n-11*a)%2 or (a==0 and 0<n<14) or (a==1 and n<=19) or (a,n)==(2,24): continue
                # Implied FULL shell vanishings, not a general unit/full identification.
                if (a,n) in ((0,24),(0,26),(1,21),(2,28)): continue
                c=tuple((g[i]+5*g[i+1])*pow(den,-1,7)%7 for i in (0,2))
                yield a,n,g,c,(2 if a else 1)

def row(o,sh,ij,points):
    i,j=ij; res=Counter(); den=1 if sh is None else 3
    def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
    for a,n,g,c,m in points:
        v=anti(tuple(dot(r,c)%7 for r in o))
        if (a,n)==(1,25): a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res


# Use residual unknown for the positive-charge raw127 sector after subtracting
# its nine translates per neutral 018 vector. All variables are nonnegative.
def angular():
    group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2)
            if (i*i+j*j)%7==1 for t in (-1,1)]
    assert len(set(group))==16
    pt={s:list(pts(s)) for s in shifts}
    rows=[];keys=set()
    for g in group:
        for sh in shifts:
            for ab in pairs:
                r=row(g,sh,ab,pt[sh])
                for (a,n,c),v in r.copy().items():
                    if (a,n)==(1,27): r[0,18,c]+=9*v
                keys.update(r); rows.append(r)
    sv=sorted(k for k in keys if k[:2]==(0,16))
    assert [z[2] for z in sv]==[(1,3),(1,4),(3,1),(3,6)]
    t=(0,16,(1,3)); partner=(0,16,(3,6))
    assert dot(t[2],partner[2])%7==0
    # After a change of coordinates under the dihedral group, the two
    # potentially used sectors are precisely {t, partner}; show both end bounds
    # cover every choice of a designated t and its perpendicular partner.
    assert {anti(tuple(x%7 for x in times(g,t[2]))) for g in group}=={z[2] for z in sv}
    for k in sv:
        if k not in (t,partner):rows.append({k:1})
    # Exact forward row echelon basis, independent of solver or preselection.
    B={}
    def red(r,add=False):
        r={k:Fraction(v) for k,v in r.items() if v}
        while r:
            p=min(r);u=r[p]
            if p not in B:
                if add:B[p]={k:w/u for k,w in r.items()}
                break
            for k,w in B[p].items():
                x=r.get(k,0)-u*w
                if x:r[k]=x
                else:r.pop(k,None)
        return r
    for r in rows:red(r,True)
    a=(0,14,(0,0));b=(1,23,(0,0))

    # Independently reconstruct the exact product of the unaveraged harmonic rowspace
    # and the fixed-H station chart. The sparse certificates are printed by the checker
    # only after checking every coordinate of both factors separately.
    from pathlib import Path
    import sys, ast, gzip, json, hashlib
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('allrank-trip-joint-reduced.json.gz')
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
    with gzip.open(path,'rt')as file:V=json.load(file)
    assert V['rank']==3471 and V['total']==3591 and len(V['basis'])==120
    vr=dict(V['ie']);native=V['native']
    def nativeadd(dest,row,coef):
        for j,entry in enumerate(row):dest[j]+=Fraction(entry)*coef
    allkeys=keys.copy() # captured before the local certificate list
    cert=json.loads(r'''[["L","16431/1205",[["i:nn:(0, 'W', (-4, 70, 3, 3))","146454/3175175"],["i:nn:('T0', 'W', (-5, 67, 2, 2, 3))","5199117/6350350"],["i:nn:('T0', 'W', (-4, 70, 1, 3, 3))","5199117/12700700"],["i:nn:('T1', 'W', (-5, 71, 0, 3, 3))","7608/6025"],["i:nn:('T1', 'W', (-5, 71, 2, 3, 1))","3804/6025"],["i:nn:('T1', 'W', (-4, 70, 0, 3, 3))","219681/3175175"],["a:(0, 14, (0, 0))","73/3615"],["a:(0, 18, (2, 3))","2/1205"],["a:(0, 20, (0, 3))","206/3615"],["a:(0, 20, (1, 1))","487/25305"],["a:(0, 20, (3, 0))","1018/25305"],["a:(0, 22, (1, 2))","33/1205"],["a:(0, 22, (1, 5))","101/3615"],["a:(2, 26, (2, 3))","10/241"],["a:(2, 26, (3, 2))","52/1205"],["a:(2, 30, (2, 6))","2/3615"],["a:(2, 32, (0, 1))","113/25305"],["a:(2, 32, (2, 5))","51/8435"],["a:(3, 33, (2, 6))","2/3615"],["a:(3, 35, (1, 0))","457/8435"],["a:(3, 35, (2, 2))","4169/101220"],["a:(3, 35, (2, 5))","67/14460"],["a:(4, 44, (0, 2))","45247/1012200"],["a:(4, 44, (2, 0))","11887/1012200"],["a:(4, 44, (3, 3))","2571/337400"],["a:(4, 44, (3, 4))","13553/1012200"],["stations","2/15"],["mean:U018","-317/3615"],["couple","212071/14460"],["mean:U337","-317/14460"],["abs:024","-317/7230"],["abs:026","-317/14460"],["abs:125","-317/2410"],["abs:228","-317/14460"],["abs:121","-3487/14460"],["mean:U226","634/3615"],["mean:U230","-317/7230"],["mean:U016","2853/2410"],["mean:U020","-317/2892"],["unit","16431/1205"],["mean:W123","-317/4820"],["mean:W014","317/14460"]]],["ratio2","135119/381429",[["i:S","11723/254286"],["i:nn:(1, 'W', (-6, 68, 1, 2))","4928/4709"],["a:(0, 18, (2, 3))","7585/381429"],["a:(0, 18, (2, 4))","7585/381429"],["a:(0, 20, (1, 6))","1316/22437"],["a:(0, 20, (3, 0))","15065/381429"],["a:(1, 29, (0, 3))","79123/267763158"],["a:(1, 29, (1, 6))","1381037/267763158"],["a:(2, 22, (0, 0))","106528/381429"],["a:(2, 26, (2, 3))","6250358/133881579"],["a:(2, 26, (3, 2))","80923/381429"],["a:(2, 26, (3, 5))","22153615/133881579"],["a:(2, 32, (0, 1))","7628851/267763158"],["a:(2, 32, (2, 5))","4432211/267763158"],["a:(3, 33, (1, 5))","1538/127143"],["a:(3, 33, (2, 6))","1538/127143"],["a:(3, 35, (1, 0))","4737337/29751462"],["a:(3, 35, (2, 2))","1944143/29751462"],["a:(4, 44, (0, 2))","147434/1652859"],["a:(4, 44, (2, 0))","19138/381429"],["a:(4, 44, (3, 4))","8719/291681"],["a:(4, 46, (0, 0))","4387/762858"],["stations","33311/254286"],["mean:U018","-256/42381"],["couple","-3157349/762858"],["mean:U337","-64/42381"],["mean:W222","-512/42381"],["abs:024","-128/42381"],["abs:026","-64/42381"],["abs:125","-128/14127"],["abs:228","-64/42381"],["abs:121","-704/42381"],["mean:U226","512/42381"],["mean:U230","-128/42381"],["mean:U016","384/4709"],["mean:U020","-320/42381"],["unit","135119/381429"],["mean:W123","10571/254286"],["mean:W014","-81677/254286"]]]]''')
    for tag,bound,terms in cert:
        assert tag in ('L','ratio2')
        # target minus the linear sum; a positive lower bound is encoded by
        # an affine constant in the station normalization "_o=1".
        residual=Counter({t:1} if tag=='L' else {t:2,partner:-1})
        c=[Fraction(0)]*120;const=-Fraction(bound)
        for nm,mul in terms:
            v=Fraction(mul)
            if nm.startswith('a:'):
                key=ast.literal_eval(nm[2:]);assert key in allkeys and v>0;residual[key]-=v
            elif nm.startswith('i:'):
                assert v>0;nativeadd(c,vr[nm[2:]],-v)
            elif nm=='stations':
                assert v>0;residual[b]-=v;residual[zero]+=99*v
            elif nm=='cap14':
                assert v>0;residual[a]+=v;residual[zero]-=4*v
            elif nm=='unit':
                nativeadd(c,native['_o'],-v);const+=v
            elif nm=='couple':
                residual[zero]-=v;nativeadd(c,native['_o'],v)
            elif nm.startswith('abs:'):
                assert nm[4:] in ('024','026','121','125','228');nativeadd(c,native['U'+nm[4:]],-v)
            elif nm.startswith('mean:'):
                typ=nm[5:];assert typ in ('U016','U018','U020','U226','U230','U337','W014','W123','W222','W339')
                active=[k for k in allkeys if k[:2]==divmod(int(typ[1:]),100)]
                assert len(active)==(1 if typ.startswith('W') else 4)
                for k in active:residual[k]-=v/len(active)
                nativeadd(c,native[typ],v)
            else:raise ValueError(nm)
        assert const==0 and not any(c) and red(residual)=={},(tag,const,red(residual))
        print(tag, bound, 'verified against all 120 station coordinates and all angular sectors;',len(terms),'nonzero terms.')
    assert Fraction(cert[0][1])>13 and Fraction(cert[1][1])>0
    cap=json.loads(r'''{"rank":40,"abs":["024","026","121","125","228"],"obj":"-016","bound":"-8900/37","i":[["fix:R","144/37"],["fix:nn:(0, 'W', (0, 20, 0, 0))","67914/57461"],["fix:nn:(1, 'W', (-7, 87, 2, 2))","190267/23125"],["fix:nn:('T0', 'W', (-7, 103, 1, 3, 3))","13186404/7788611"],["fix:nn:('T0', 'W', (-5, 83, 1, 3, 3))","4821894/7788611"],["fix:nn:('T0', 'W', (-4, 68, 1, 3, 3))","448/333"],["fix:nn:('T0', 'W', (-5, 65, 1, 1, 3))","448/333"],["fix:nn:('T1', 'W', (-7, 103, 2, 3, 2))","7567560/7788611"],["fix:nn:('T1', 'W', (-5, 71, 0, 3, 3))","5184/185"],["fix:nn:('T1', 'W', (-5, 71, 2, 3, 1))","2592/185"],["fix:nn:('T1', 'W', (-5, 67, 1, 3, 1))","1075536/23125"],["fix:nn:('T1', 'W', (-5, 69, 2, 2, 1))","2744280/7788611"],["fix:nn:('T2', 'W', (-7, 97, 3, 0, 3))","77616/57461"],["fix:nn:('T2', 'W', (-6, 82, 1, 1, 3))","358512/23125"],["fix:nn:('T2', 'W', (-6, 68, 1, 2, 1))","1254792/23125"],["fix:nn:('T2', 'W', (-7, 89, 1, 2, 1))","507276/7788611"],["fix:nn:('T2', 'W', (-4, 44, 1, 1, 2))","1571724/7788611"],["fix:nn:('T2', 'W', (-4, 58, 2, 1, 2))","507276/7788611"],["fix:nn:('T2', 'W', (-4, 72, 2, 1, 3))","828828/7788611"],["fix:nn:('T2', 'W', (-3, 35, 1, 1, 1))","1434048/23125"],["fix:nn:('T3', 'W', (-6, 66, 0, 1, 2))","112/70929"],["fix:nn:('T3', 'W', (-5, 67, 0, 2, 2))","138369/23125"],["fix:nn:('T3', 'W', (-4, 56, 1, 1, 2))","33649/4625"],["fix:nn:('T3', 'W', (-3, 35, 1, 1, 1))","119504/23125"],["fix:profile-(2, 34)-(0, 0)","630634/23365833"]],"e":[["affine","-8900/37"],["abs:024","-11/222"],["abs:121","-946861/31154444"],["abs:026","-615343/46731666"],["abs:228","-7/74"]]}''')
    c=[Fraction(0)]*120;nativeadd(c,native['U016'],-8)
    const=-Fraction(cap['bound'])
    for k,v in cap['i']:
        assert k.startswith('fix:') and Fraction(v)>0;nativeadd(c,vr[k[4:]],-Fraction(v))
    for k,v in cap['e']:
        v=Fraction(v)
        if k=='affine':nativeadd(c,native['_o'],-v);const+=v
        else:
            assert k.startswith('abs:') and k[4:] in ('024','026','121','125','228')
            nativeadd(c,native['U'+k[4:]],-8*v)
    assert const==0 and not any(c) and Fraction(cap['bound'])==-Fraction(8900,37)
    print('Every H: actual oriented eligible 016 = 8U016 <= 8900/37; 25-term exact station certificate.')
angular()

# Full four-dimensional native enumeration. No graph or projective automorphisms are factored out.
from itertools import product,combinations
from functools import lru_cache
def dot(a,b):return sum(x*y*c for x,y,c in zip(a,b,(1,1,1,3)))%7
def scale(x,c):return tuple((a*c)%7 for a in x)
def plus(x,y,c):return tuple((a+c*b)%7 for a,b in zip(x,y))
def anti(x):return min(x,scale(x,6))
def project(x):return scale(x,pow(next(y for y in x if y),-1,7))
univ=list(product(range(7),repeat=4));P=sorted({anti(x)for x in univ if dot(x,x)==2});H=sorted({project(x)for x in univ[1:]if dot(x,x)==0});print('sites',len(P),len(H))
def bmask(ss):return sum(1<<i for i in ss)
ok=[bmask([j for j,y in enumerate(P)if dot(x,y) not in (3,4)])for x in P]
globalClauses=[];bundles=[]
for h in H:
 hits={}
 for i,x in enumerate(P):
  if dot(x,h)==0:
   g=min(anti(plus(x,h,c)) for c in range(7));hits.setdefault(g,[]).append(i)
 assert len(hits)==4 and all(len(z)==7 for z in hits.values())
 groups=list(hits);a=groups[0];b=next(z for z in groups if dot(a,z)==0)
 c,d=[z for z in groups if z not in (a,b)];assert dot(c,d)==0
 masks=[bmask(hits[z])for z in [a,b,c,d]]
 bundles.append(masks)
 # Need (A and B) or (C and D), 4 covering clauses
 globalClauses.extend([k|l for k in masks[:2]for l in masks[2:]])


N=len(P);nodes=0;hist={};solutions=set();AM=(1<<N)-1
def dfs(cand,S):
 global nodes
 nodes+=1
 best=None;w=100
 for clause in globalClauses:
  if clause&S:continue
  j=clause&cand;z=j.bit_count()
  if z<w:
   best=j;w=z
   if not z:break
 if best is None:
  al=AM;t=S
  while t:
   b=t&-t;t^=b;al&=ok[b.bit_length()-1]
  # External candidates not excluded by points in S: pairwise mutually compatible.
  assert all(not(al&~ok[i])for i in range(N)if al>>i&1)
  solutions.add(al);return
 while best:
  b=best&-best;best^=b;cand^=b;i=b.bit_length()-1;dfs(cand&ok[i],S|b)
dfs(AM,0)
from collections import Counter
print('FULL',nodes,len(solutions),Counter(x.bit_count()for x in solutions))
assert (len(P),len(H),len(globalClauses))==(175,50,200)
assert nodes==25737 and Counter(q.bit_count()for q in solutions)=={14:100,20:980}
for mask in solutions:
    cards=Counter();single=0
    for B in bundles:
        a,b,c,d=[mask&b for b in B]
        assert (bool(a) and bool(b) and not(c or d)) or (bool(c) and bool(d) and not(a or b))
        for v in (a,b,c,d):
            if v:cards[v.bit_count()]+=1
            if v.bit_count()==1:single|=v
    assert single==mask # Every point is forced, individually, with weight at least 14.
    assert cards==({1:98,7:2} if mask.bit_count()==14 else {1:70,3:30})
    if mask.bit_count()==14:
        hbig=[b for b in bundles if sorted((w&mask).bit_count()for w in b)==[0,0,7,7]]
        assert len(hbig)==1 and sum(w&mask for w in hbig[0])==mask
        assert 2*14*14>Fraction(8900,37)
    else:
        # Label physical directions by their number of triple buckets.
        L={i:0 for i in range(N) if mask>>i&1}
        flags=[]
        for B in bundles:
            active=[q&mask for q in B if q&mask];flags.append(active)
            for q in active:
                if q.bit_count()==3:
                    for i in L:L[i]+=((q>>i)&1)
        assert Counter(L.values())=={3:10,6:10}
        pairs=Counter(); incidence={i:Counter() for i in L}
        for active in flags:
            grouped=[tuple(i for i in L if q>>i&1)for q in active]
            shape=tuple(sorted(tuple(sorted(L[i] for i in tt))for tt in grouped))
            pairs[shape]+=1
            for tt in grouped:
                for i in tt:incidence[i][tuple(sorted(map(len,grouped))),len(tt)]+=1
        assert pairs=={((3,),(6,)):20,((3,),(3,6,6)):30}
        for i,sig in incidence.items():
            assert sig==({((1,1),1):2,((1,3),1):3,((1,3),3):3}
                          if L[i]==3 else {((1,1),1):2,((1,3),3):6})
        # Summing 2 m_singleton > m_other over the 20 symmetric pairs gives
        # 2 y > x, and over the 30 triple/singletons gives 6 x > 3 x + 6 y.
        # They are incompatible for x=sum of type-3 masses,y=sum of type-6.

print('Each terminal fails. None survives (absolute or ratio obstruction).')
