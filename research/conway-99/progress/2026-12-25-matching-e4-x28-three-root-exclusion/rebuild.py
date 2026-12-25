from signed import *
import importlib.util
import geom as G
def eord(pp,flags):return tuple(2*pp[i//2]+((i%2)^(flags>>(i//2)&1))for i in range(8))
def maps0(X,k):
 rps=[eord(tuple(t)+(3,),m)for t in permutations(range(3))for m in range(16)]
 cps=[eord(t,m)for t in (list(permutations(range(4)))if k=='z'else[tuple(u)+(3,)for u in permutations(range(3))])for m in range(16 if k=='z'else 8)]
 ans=None;zs=[];FX=trans(X)
 for rp in rps:
    Y=[sum((c>>z&1)<<i for i,z in enumerate(rp))for c in FX]
    rows=[tuple(sorted(Y[2*i:2*i+2]))for i in range(4)]
    out=tuple(z for part in (sorted(rows)if k=='z'else sorted(rows[:3])+[tuple(Y[6:8])])for z in part)
    if ans is None or out<ans:ans=out;zs=[]
    if out==ans:zs.append((rp,Y))
 g=[]
 for rp,Y in zs:
    for cp in cps:
       if tuple(Y[z]for z in cp)!=ans:continue
       R=rp+tuple(8+cp[i]//2 for i in (0,2,4,6))+(12,)
       C=cp+tuple(8+rp[i]//2 for i in (0,2,4))
       g.extend([(R,C+(11,12)),(R,C+(12,11))])
 assert g;return g
def transform(X,k,B):
 if (list(map(bc,X))+list(map(bc,trans(X)))).count(2)>1:return set()
 g=maps0(X,k);V=set()
 for b in B:
    V.add(min(tuple(sum((b[a]>>j&1)<<v for v,j in enumerate(cp))for a in rp)for rp,cp in g))
 return V
def rebuild():
 F={k:set()for k in 'ez'};nf=0
 for r in reps:
    m,items=collect(r);nf+=m
    for k in F:F[k].update(map(tuple,items[k]))
 assert nf==17014 and len(F['e'])==790 and len(F['z'])==1052
 boards=[];st={}
 for k in 'ez':
    U=set();count=Counter()
    for i,X in enumerate(sorted(F[k])):
        B,c=run((k,i,X));count.update(c);count['filtered']+=len(B)
        if B:U.update(transform(X,k,B))
    Q=[list(v)for v in sorted(U)if G.psd(G.basemat(v)[1])]
    count['classes']=len(U);count['PSD']=len(Q);st[k]=dict(count)
    assert (count['mid'],count['raw'],count['filtered'],count['classes'],count['PSD'])==((2422,18748,18584,4668,3964)if k=='e'else (4768,31224,31084,9224,7304)),st
    boards+=Q
 return boards,st
