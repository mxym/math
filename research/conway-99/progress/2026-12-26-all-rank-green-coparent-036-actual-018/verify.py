"""Full labelled finite calculation; CPython 3.10+, no third-party libraries."""
from itertools import combinations, combinations_with_replacement
from collections import Counter,defaultdict
R=(53,77,83,106,154,166,169,212);L,H=255,65280;ALL=L|H
nb=[x<<8 for x in R]+[sum(1<<i for i,q in enumerate(R) if q>>j&1) for j in range(8)]
xs=lambda m:[i for i in range(16) if m>>i&1]
mask=lambda xs:sum(1<<j for j in xs)
cnt=int.bit_count
gr={}
for p,q in combinations(range(8),2):
    nv=H&~(nb[p]|nb[q])
    if cnt(nv)==2:
        r=(1<<p)|(1<<q)|nv
        gr[r]=mask(i for i in range(16) if cnt(nb[i]&r)==2)
assert len(gr)==20
sel=[mask((0,1,2,7,9,11,13,15))];sel.append(ALL^sel[0])
assert all(sum(cnt(nb[i]&s) for i in xs(s))==8 for s in sel)
def projections():
    states=defaultdict(set);tested=Counter()
    for d in range(5):
        for ag in combinations(range(16),d+2):
            A=mask(ag)
            vr=[r for r,k in gr.items() if cnt(r&A)==2 and not(A&~(r|k))]
            if not vr:continue
            for op in combinations(xs(ALL^A),d):
                O=mask(op); roots=[r for r in vr if not (r&O)]
                if not roots:continue
                X=A|O;fp=(A&L)|(O&H);fn=X^fp;I=xs(X)
                if any(nb[i]&(fp if fp>>i&1 else fn) for i in I):continue
                if any(cnt(nb[i]&nb[j])+1-cnt(nb[i]&nb[j]&X)>2 for i,j in combinations(I,2) if bool(fp>>i&1)==bool(fp>>j&1)):continue
                tested[d]+=1;order=sorted(I,key=lambda i:-cnt(nb[i]&X))
                def embed(mp,used):
                    if len(mp)<len(I):
                        i=order[len(mp)]
                        for j in xs((L if fp>>i&1 else H)&~used):
                            if any(bool(nb[i]>>k&1)!=bool(nb[j]>>l&1) or
                                   cnt(nb[i]&nb[k])+cnt(nb[j]&nb[l])-cnt(nb[i]&nb[k]&X)>2-int(bool(nb[i]>>k&1))
                                   for k,l in mp.items()):continue
                            mp[i]=j;embed(mp,used|1<<j);del mp[i]
                        return
                    for s in sel:
                        z=mask(i for i,j in mp.items() if s>>j&1)
                        if cnt(z&A)-cnt(z&O)!=2:continue  # b dot x_f
                        for r in roots:
                            hats=gr[r]; hp=hn=0
                            for i in I:
                                sign=1 if i<8 else -1;f=sign*(1 if A>>i&1 else -1)
                                a=sign*(1 if r>>i&1 else 0 if hats>>i&1 else -1)
                                h=a+(f if z>>i&1 else 0)-f
                                if not(-1<=h<=1 and h*f>=0 and h*a>=0):break
                                if h==f:
                                    if h>0: hp+=1
                                    else: hn+=1
                            else:
                                if hp<=1 and hn<=1: states[r].add((A,O,z))
                embed({},0)
    return states,tested
def joins(sts):
    counts=Counter();outputs=set()
    for r,S in sts.items():
        hats=gr[r]
        for F,T in combinations_with_replacement(sorted(S),2):
            a,o,z=F;aa,oo,zz=T;X=a|o;Y=aa|oo;shared=X&Y
            if a&oo or aa&o or shared&~(z&zz):continue
            pos=(a&L)|(o&H)
            if cnt(shared&pos)>1 or cnt(shared&~pos)>1:continue
            counts['two_root']+=1
            f=[(1 if i<8 else -1)*(1 if a>>i&1 else -1 if o>>i&1 else 0) for i in range(16)]
            h=[(1 if i<8 else -1)*(1 if aa>>i&1 else -1 if oo>>i&1 else 0) for i in range(16)]
            out=[(1 if i<8 else -1)*(1 if r>>i&1 else 0 if hats>>i&1 else -1) for i in range(16)]
            g=[j+k-v for j,k,v in zip(f,h,out)]
            if max(map(abs,g))>1:continue
            if any(g[i]!=(f[i] if z>>i&1 else 0) for i in xs(X)):continue
            if any(g[i]!=(h[i] if zz>>i&1 else 0) for i in xs(Y)):continue
            counts['common_g']+=1
            ok=True
            for i in range(16):
                if not g[i]:continue
                for v in (f,h):
                    neigh=xs(nb[i]);hit=[j for j in neigh if v[j]]
                    if v[i]:
                        if any(g[j]==g[i] for j in neigh):ok=False
                    else:
                        if sum(v[j]==1 for j in hit)>1 or sum(v[j]==-1 for j in hit)>1:ok=False
                        if any((v[j]==g[i])!=(g[j]==0) for j in hit):ok=False
            if not ok:continue
            assert F==T and o==0 and a==z and not(a&~r) and cnt(a&L)==cnt(a&H)==1
            outputs.add((r,a))
    return counts,outputs
if __name__=='__main__':
    states,tested=projections();classes=Counter(cnt(o) for S in states.values() for a,o,z in S)
    counts,outputs=joins(states)
    assert classes=={0:80,1:384,2:104} and len(outputs)==80
    # Scalar checks for the root matching and true blind 018 budget.
    assert 60+42-2*42==18
    assert [84-28*t for t in range(4)]==[84,56,28,0]
    assert 126-14>84 and 168>84
    assert (42 not in {84,56,28,0}) and 84-28==56
    assert 4*21-7*4>28
    for e in range(10):
        maxblind=(72-e)-(54+8*e)-(90-4*e)+81
        assert maxblind==9-5*e
    print('PASS: full labelled 016 overlap core attempts',dict(sorted(tested.items())),'projection states',dict(sorted(classes.items())),'joined',dict(counts),'survivors',len(outputs),'true018 inverse 4/2')
