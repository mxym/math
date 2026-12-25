"""Four-17-core conditional inventory. Only Python standard library, exact integers."""
from pathlib import Path
from itertools import combinations as P, combinations_with_replacement as CR, product,permutations
from math import comb
import json
from functools import lru_cache
D=Path(__file__).parent
read=lambda f:[json.loads(s)for s in (D/f).read_text().splitlines()]
PAT={'1111':(0,0,0,0),'1112':(0,0,0,1),'1122':(0,0,1,1),'1134':(0,0,1,2)}
def delta(p,i,j):return 2 if p[i]==p[j]else 1 if {p[i],p[j]}=={1,2}else 3
def tup(p):return tuple(delta(p,i,j)for i,j in P(range(4),2))
C=[p for p in product(range(7),repeat=2)if sum(x*x for x in p)%7==5]
def oh(a,b):return next((k for k in range(17,21)if (k-4-3*sum(x*y for x,y in zip(a,b)))%7==0),0)
profiles={}
for lab in CR(C,4):
    if any(tuple(sorted(oh(x,y)for x,y in P(tr,2)))not in ((19,19,19),(19,20,20),(18,20,20))for tr in P(lab,3)):continue
    ds={tuple(oh(q[i],q[j])-17 for i,j in P(range(4),2))for q in permutations(lab)}
    hit=[ty for ty,p in PAT.items()if tup(p)in ds];assert len(hit)==1
    profiles[hit[0]]=sum(next(iter(ds)))
assert set(profiles)==set(PAT)
targets={(ty,e)for ty,B in profiles.items()for e in range(18)if (160+2*B)*(748-18*e)>=8092*16}
def elem(ty,seq,e):
    p=PAT[ty];g=max(seq)+1;ns=[seq.count(i)for i in range(g)]
    ps=[(a,b)for a,b in CR(range(g),2)if a!=b or ns[a]>=2]
    pc=[]
    for ab in ps:
        dl=[delta(p,i,j)for i,j in P(range(4),2)if tuple(sorted((seq[i],seq[j])))==ab]
        assert len(set(dl))==1
        pc.append(sum(dl))
    n=[17,18+sum(pc),*[16*ns[i]-sum(z*((a==i)+(b==i))for z,(a,b)in zip(pc,ps))for i in range(g)],*pc]
    wt=[ns,[0]*g,*[[int(i==j)for i in range(g)]for j in range(g)],*[[int(i==a)+int(i==b)for i in range(g)]for a,b in ps]]
    assert sum(n)==99
    cols=[]
    for w in range(len(n)):
        if not n[w]:continue
        for hk in range(7):
            if w==0 and hk>e:continue
            rem=[(6-hk)*n0-4*v0 for n0,v0 in zip(ns,wt[w])]
            if min(rem)<0:continue
            def go(i,x,r,total):
                if i==len(ps):
                    h=(hk,14-hk-total-sum(r),*r,*x)
                    if all(0<=a<=b-(j==w)for j,(a,b)in enumerate(zip(h,n))):cols.append((w,h))
                    return
                a,b=ps[i]
                for v in range(min(pc[i],14-hk-total,r[a]//(1+(a==b)),r[b])+1):
                    u=r[:];u[a]-=v;u[b]-=v
                    go(i+1,x+[v],u,total+v)
            go(0,[],rem,0)
    return n,cols
def check(n,cols,rows,lo,rhs,e=1,cuts=()):
    def y(r):
        typ,i=r[:2]
        if typ=='cut':
            key,sgn,b=cuts[i];assert r[-1]>=0
            return b if sgn=='<='else -b
        if typ=='n':return n[i]
        if typ=='edges':return 2*e
        if typ=='sym':return 0
        assert typ=='A2';j=r[2];return 12*(i==j)*n[i]+2*n[i]*n[j]
    assert sum(r[-1]*y(r)for r in rows)==rhs<0
    terms=[(r[0],r[1],r[2]if len(r)==4 else 0,r[-1])for r in rows]
    cutdict={}
    for i,(a,op,b)in enumerate(cuts):cutdict[i]=(a,1 if op=='<='else -1)
    mm=None
    for w,h in cols:
        z=0
        for tag,i,j,c in terms:
            if tag=='A2':v=h[i]*h[j]+(w==i)*h[j]
            elif tag=='sym':v=(w==i)*h[j]-(w==j)*h[i]
            elif tag=='n':v=int(w==i)
            elif tag=='edges':v=(w==0)*h[0]
            else:
                key,ss=cutdict[i];v=ss*int(key==(w,*h))
            z+=c*v
        mm=z if mm is None else min(mm,z)
    assert mm==lo>=0
reg=read('regular.jsonl')
assert {(d['typ'],d['e'])for d in reg}==targets-{('1122',1)} and len(reg)==15
for d in reg:
    n,cols=elem(d['typ'],d['seq'],d['e'])
    assert len(cols)==d['cols'];check(n,cols,d['weights'],d['lo'],d['rhs'],d['e'])
print('15 regular parameter certificates PASS')
hists=[(u, v,34-u-v-w-s,s,w)for u in range(2)for v in range(4)for w in range(4)if 3*u+v+w==3 for s in [4+2*u+v-2*w]if s>=0]
assert hists==[(0,1,30,1,2),(0,2,27,4,1),(0,3,24,7,0),(1,0,27,6,0)]
base,basecols=elem('1122',list(range(4)),1)
@lru_cache(None)
def heights(hist):
    # Order: two K-edge ends, 15 isolates; five other height cells 2..6; four singles and six pair cells.
    n=[2,15,*hist,*base[2:]];cols=[]
    for w,h in basecols:
        hk=h[0]
        if w>=2 and hk!=2:continue
        if w==1 and (not 2<=hk<=6 or not hist[hk-2]):continue
        for he in range(min(2,hk)+1):
            if w==0 and he!=hk:continue
            ww=(0 if hk else 1)if w==0 else hk if w==1 else w+5
            # A^2 1_K, subtract known neighbour contributions of K and the occupied 48 sites.
            v=34+12*(w==0)-hk-he-2*sum(h[2:])
            for a2 in range(hist[0]+1):
                for a3 in range(hist[1]+1):
                    for a6 in range(hist[4]+1):
                        left=h[1]-a2-a3-a6;s=v-2*a2-3*a3-6*a6-4*left
                        alloc=(a2,a3,left-s,s,a6)
                        if all(0<=c<=num-(w==1 and hk==j+2)for j,(c,num)in enumerate(zip(alloc,hist))):
                            cols.append((ww,(he,hk-he,*alloc,*h[2:])))
    assert len(cols)==len(set(cols))
    return n,cols
records=read('heights.jsonl');assert [tuple(d['hist'])for d in records]==hists[:2]
for d in records:
    n,cols=heights(tuple(d['hist']));assert len(cols)==d['cols']
    check(n,cols,d['weights'],d['lo'],d['rhs'])
print('2 height profiles PASS')
n,cols=heights(hists[3]);keys=set((w,*h)for w,h in cols)
nodes={};leaves=read('leaves.jsonl')
for d in leaves:
    path=tuple((tuple(k),op,x)for k,op,x in d['path'])
    assert all(k in keys and k[0]>=11 and op in ('<=','>=') for k,op,x in path)
    for i,z in enumerate(path):nodes.setdefault(path[:i],set()).add(z)
    assert path not in nodes;nodes[path]=set()
    check(n,cols,d['W'],d['lo'],d['rhs'],cuts=path)
for pre,ch in nodes.items():
    if ch:
        assert len(ch)==2
        a,b=sorted(ch,key=lambda x:x[1]);assert a[0]==b[0]and a[1]=='<='and b[1]=='>='and b[2]==a[2]+1
assert len(leaves)==15 and len(nodes)==29
print('29-node complete integer tree PASS (15 Farkas leaves). Only height profile (0,3,24,7,0) survives these tests.')
