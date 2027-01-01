# Exact arithmetic and signed-coordinate replay; Python 3, standard library.
from itertools import combinations,product
from math import comb

def shift(N,q,vs,sg,edges):
    return N+23*len(vs)+2*sum(a*(7*v+2*q) for a,v in zip(sg,vs))+2*sum(
        sg[i]*sg[j]*(2-7*((i,j) in edges)) for i,j in combinations(range(len(vs)),2))
def DS(n,e):return 23*n+4*comb(n,2)-14*e
edge={(0,1)}
path={(0,1),(1,2)}
assert shift(37,1,[-2],[1],set())==36 and shift(37,1,[2],[-1],set())==28
assert shift(36,2,[1],[-1],set())==37 and shift(28,0,[1],[-1],set())==37
for j in (0,1):
    ed=edge if j else set()
    for t in (-1,1):
        assert shift(28,0,[2*t]*2,[-t]*2,ed)==22-14*j
        # Opposite charge after shift, wrong-signed pivots if equality.
        assert j or 2*t-3*t==-t
    assert shift(36,2,[-2,-2],[1,1],ed)==46-14*j
    assert 48==44+2*2
assert shift(28,0,[3],[-1],set())==9<11
assert shift(36,2,[3],[-1],set())==9<11
assert shift(36,2,[-3],[1],set())==25<33
assert shift(23,1,[-2],[1],set())==22 and -2+3==1
assert shift(36,2,[-2],[1],set())==39 and 39-33<2*4

# For every external role: f, endpoint hits u,v, forward maps, swap, both defects.
roles=0
for F,u,v in product(range(-5,6),range(2),range(2)):
    Y=F-v; Z=-F-u
    if max(abs(Y),abs(Z))>2:continue
    roles+=1
    assert abs(F)<=2 and Y+Z==-u-v
    assert (Y+v,-Z-u)==(F,F)
    assert F+u-v==Y+u==-Z-v  # swapped (q,p)
    iscap=bool(u*v)
    aa=(F==2)+(F==1 and u and not iscap)
    bb=(F==-2)+(F==-1 and v)
    assert aa==(Z==-2 and not iscap)
    assert bb==(Y==-2)
    assert aa==(Y==2)+(Y==1 and bool(u or v))
    if iscap:
        assert F in (-1,0,1) and Y<=0 and Z<=0
    if Y==2:assert not (u or v)
assert [(2-1,3-2),(-2+3,-1+2)]==[(1,1)]*2
for a,b in product(range(2),repeat=2):
    assert (not (a or b))==1-a-b+a*b
    assert 1-a-b<=int(not(a or b))<=min(1-a,1-b)
# Triangle-free positive graphs with at most one continuation per edge.
admiss=[0]*8
for maskcount in (6,7):
    ed=list(combinations(range(maskcount),2))
    # Delta<=2 and at most 2 edges per connected component => at most floor(2n/3).
    # Enumerate *all* graphs of maximum degree two first (no edge-count cap).
    def rec(i,masks):
        if i==len(ed):
            for a,b in ed:
                if not ((masks[a]>>b)&1):continue
                if masks[a]&masks[b] or masks[a].bit_count()+masks[b].bit_count()>3:return
            comp=[]; seen=set()
            for a in range(maskcount):
                if a in seen:continue
                wave={a};c=set()
                while wave:
                    v=wave.pop()
                    if v in c:continue
                    c.add(v)
                    wave.update(j for j in range(maskcount) if masks[v]>>j&1 and j not in c)
                seen|=c
                de=sorted(masks[i].bit_count() for i in c)
                assert de in ([0],[1,1],[1,1,2])
                comp.append(de)
            paths=comp.count([1,1,2]); marked=sum(2*(masks[a].bit_count()+masks[b].bit_count()-2) for a,b in ed if masks[a]>>b&1)
            assert marked==4*paths
            admiss[maskcount]+=1; return
        a,b=ed[i];rec(i+1,masks)
        if max(masks[a].bit_count(),masks[b].bit_count())>=2:return
        masks[a]^=1<<b;masks[b]^=1<<a
        rec(i+1,masks)
        masks[a]^=1<<b;masks[b]^=1<<a
    rec(0,[0]*maskcount)

assert DS(3,2)==53 and DS(3,3)==39 and DS(2,1)==36
assert shift(36,2,[1,1,1],[-1]*3,path)==23
assert shift(23,1,[1,0,1],[-1]*3,path)==36
assert [3-d-1 for d in (1,2,1)]==[1,0,1]
assert [3-d-v for d,v in zip((1,2,1),(1,0,1))]==[1,1,1]
for f,h in product(range(-2,3),range(4)):
    # R=D_path-Y at a vertex off the path. The only way R=+2.
    if -h-f==2:assert f==-2 and h==0
# Paths / zero-slot counts of genuine 123, without declaring h<=2 at zeros.
for e in (0,1):
    ne=1+e
    d=[3]* (2*ne)+[2]*(17-2*ne)
    assert sum(d)==36+2*e
    assert sum(comb(x,2) for x in d)==17+4*ne
    assert 30-e-sum(comb(x,2) for x in d)==9-5*e
    assert (6-2*e)+ne in (7,6)
# Negative-cap and zero-cap receipts; exterior vertex sees <=1 triangle
# site. An additional positive at zero cap gives cost22 with wrong +1.
assert shift(36,2,[1,1,0,1],[-1]*4,{(0,1),(0,2),(1,2),(2,3)})==22
assert 3-1-1==1
for f,h in product((-1,0,1),(0,1)):
    if f==1 and h:continue
    assert abs(-h-f)<=1 and -h-(-h-f)==f
for e in range(15):
    for wp,wn in product(range(30),repeat=2):
        if wp+84+8*e+wn+69-4*e<=182-e:assert 5*e+wp+wn<=29 and e<=5
assert all(comb(k,2)>=k-1 for k in range(15))
print('signed roles',roles,'admissible six/seven graphs',admiss[6:],'; paths, stocks, 028 wedge bound PASS')

