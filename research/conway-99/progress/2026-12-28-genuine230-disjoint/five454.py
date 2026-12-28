#!/usr/bin/env python3
"""Rank-38 454 five-special-point inventory; exact, no package dependencies."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import argparse, gzip, hashlib, json, math, tarfile
from fractions import Fraction as F
def gauss(a,b):
    t=[[F(x) for x in r]+[F(y)] for r,y in zip(a,b)]
    for i in range(len(t)):
        j=next(k for k in range(i,len(t)) if t[k][i]);t[i],t[j]=t[j],t[i];t[i]=[x/t[i][i] for x in t[i]]
        for j in range(len(t)):
            if j!=i:t[j]=[x-t[j][i]*y for x,y in zip(t[j],t[i])]
    return [r[-1] for r in t]
def canonical(q,n,ed,v):
    k=len(v); a=[[int(tuple(sorted((i,j))) in ed) for j in range(k)] for i in range(k)]
    mat=[[1]*k+[-9]]+[[int(i==j)*3-a[i][j] for j in range(k)]+[1] for i in range(k)]
    out=[]
    for p in permutations(range(k)):
        if any(a[i][j]!=a[p[i]][p[j]] for i,j in combinations(range(k),2)):continue
        for sg in (-1,1):
            u=sg*q;w=[sg*v[i] for i in p];*x,h=[-math.floor(z) for z in gauss(mat,[u]+w)]
            u1=u+sum(x);n1=n+23*sum(y*y for y in x)+2*sum(y*(7*z+2*u) for y,z in zip(x,w))
            n1+=2*sum(x[i]*x[j]*(2-7*a[i][j]) for i,j in combinations(range(k),2))
            out.append([u1-9*h,n1-22*u1*h+99*h*h]+[w[i]+3*x[i]+h-sum(a[i][j]*x[j] for j in range(k)) for i in range(k)])
    return min(out)
top={0:(),1:((0,1),),'T0':(),'T1':((0,1),),'T2':((0,1),(1,2)),'T3':((0,1),(0,2),(1,2))}
cnt={0:4158,1:693,'T0':98406,'T1':49896,'T2':8316,'T3':231}
def labels(t):return range(2 if type(t)==int else 3)
def tint(t,v):return str(t)+':'+','.join(str(z) for z in v)
def colored(t,v):
    r=labels(t);a=set(top[t]);return min(tuple(v[p[i]] for i in r) for p in permutations(r) if all(((i,j) in a)==(tuple(sorted((p[i],p[j]))) in a) for i,j in combinations(r,2)))
def chart(raw,q,n,t,v):
    k=canonical(q,n,set(top[t]),v);W=[t,'W',k];C=[t,'C',k]
    if W not in raw:return None
    a=Counter({raw.index(W):344})
    if C in raw:a[raw.index(C)]-=343
    return a
def slots(a):
    # Return the unlabeled physical motif, transporting signs to our standard positions.
    k=len(a);edges=sum(a[i][j] for i,j in combinations(range(k),2));t=edges if k==2 else 'T'+str(edges)
    for p in permutations(range(k)):
        if all(bool(a[p[i]][p[j]])==((i,j) in top[t]) for i,j in combinations(range(k),2)):return t,p
    raise AssertionError
def shape(bits,m,extra=True):
    pair=list(combinations(range(5),2));adj=[set() for _ in range(5)]
    for k,(i,j) in enumerate(pair):
        if bits>>k&1:adj[i].add(j);adj[j].add(i)
    PP=set(range(m,5));MM=set(range(m));Ep=[(i,j) for i,j in pair if i in PP and j in PP and j in adj[i]];Em=[(i,j) for i,j in pair if i in MM and j in MM and j in adj[i]]
    if any(len(adj[i]&adj[j])>2-int(j in adj[i]) for i,j in pair):return
    if any(len(adj[i]&PP)>1 for i in PP):return
    if Em:
        if m!=2:return
        i,j=Em[0];a=adj[i]&PP;b=adj[j]&PP
        if (len(a),len(b),len(a&b))!=(2,2,1):return
        c=next(iter(a&b));s=next(iter(a-b));t=next(iter(b-a))
        if adj[c]&PP or PP!={s,t,c}:return
    for x in range(5):
        p=len(adj[x]&PP);d=len(adj[x]&MM);v=1 if x in PP else -2
        nn=4*v+8+p-2*d  # d_{-1}=4Y(x)+8+d_P-2d_M
        if not 0<=nn<=14-p-d:return
    for i,j in Ep:
        if any(not(adj[x]&{i,j}) for x in MM):return
        w=[(1 if x in PP else -2)-(3*int(x in (i,j))-int(i in adj[x])-int(j in adj[x])) for x in range(5)]
        if not set(w)<=set((-1,0,1)):return
        wp={i for i,x in enumerate(w) if x==1}
        if len(wp)>4 or any(len(adj[i]&wp)>1 for i in wp):return
    if len(Ep)==2:
        l=[sum(3*int(x in e)-sum(u in adj[x] for u in e) for e in Ep)-(1 if x in PP else -2) for x in range(5)]
        if not set(l)<=set((-1,0,1)):return
    if extra and not exterior(adj,PP,MM,Ep):return
    return adj,Ep,Em
def exterior(adj,P,M,E):
    # All 94 unnamed sites Y(x)=0 or -1.  Enumerate high incidence masks;
    # pair, singleton and empty counts are then forced. Branch positive cells only.
    masks=range(32);pair=list(combinations(range(5),2))
    def members(mask):return [j for j in range(5) if mask>>j&1]
    inf=[members(k) for k in masks]
    pairidx=[[i for i,(a,b) in enumerate(pair) if a in k and b in k] for k in inf]
    req=[2-int(j in adj[i])-len(adj[i]&adj[j]) for i,j in pair];deg=[14-len(s) for s in adj]
    N=49-3*len(M); nn=[4*(1 if x in P else -2)+8+len(adj[x]&P)-2*len(adj[x]&M) for x in range(5)]
    allowed=[]
    for k,ii in enumerate(inf):
        pp=len(set(ii)&P);mm=len(set(ii)&M);f=[]
        for v in (0,-1):
            n1=4*v+8+pp-2*mm;n0=14-pp-mm-n1
            if min(n1,n0)<0:continue
            if v==0 and any(i in ii and j in ii for i,j in E):continue
            # If adjacent to two special neighbors, the common named neighbors of
            # this external point and each of the five named points respect lambda/mu.
            if any(len(set(ii)&adj[i])>2-int(i in ii) for i in range(5)):continue
            f.append(v)
        allowed.append(f)
    high=[k for k in range(32) if len(inf[k])>=3 and allowed[k] and all(req[i] for i in pairidx[k])];histo=[0]*32
    def signok():
        # For each fixed unsigned histogram solve its exact (small) signed splitting.
        xx=[k for k in range(32) if histo[k]]; rr=nn.copy();total=N
        for k in xx:
            if not allowed[k]:return False
            if allowed[k]==[-1]:
                total-=histo[k]
                for i in inf[k]:rr[i]-=histo[k]
        zz=sorted((k for k in xx if len(allowed[k])==2 and len(inf[k])>=2),key=lambda k:-len(inf[k]))
        base=[histo[1<<i] if len(allowed[1<<i])==2 else 0 for i in range(5)];empty=histo[0] if len(allowed[0])==2 else 0
        suffix=[base.copy() for i in range(len(zz)+1)]
        for j in range(len(zz)-1,-1,-1):
            k=zz[j];suffix[j]=suffix[j+1].copy()
            for i in inf[k]:suffix[j][i]+=histo[k]
        def rec(j,v):
            if v<0 or any(x<0 or x>b for x,b in zip(rr,suffix[j])):return False
            if j==len(zz):return 0<=v-sum(rr)<=empty
            k=zz[j]
            for b in range(min(histo[k],min(rr[i] for i in inf[k]))+1):
                for i in inf[k]:rr[i]-=b
                if rec(j+1,v-b):return True
                for i in inf[k]:rr[i]+=b
            return False
        return rec(0,total)
    def rec(j):
        if j==len(high):
            dd=deg.copy();s=sum(histo[k] for k in high)
            for k in high:
                for i in inf[k]:dd[i]-=histo[k]
            for b,(u,v) in enumerate(pair):
                k=(1<<u)|(1<<v);histo[k]=req[b];s+=req[b];dd[u]-=req[b];dd[v]-=req[b]
            if min(dd)<0:return False
            for i in range(5):histo[1<<i]=dd[i]
            histo[0]=94-s-sum(dd)
            return histo[0]>=0 and signok()
        k=high[j]
        for b in range(min(req[i] for i in pairidx[k])+1):
            histo[k]=b
            for i in pairidx[k]:req[i]-=b
            if rec(j+1):return True
            for i in pairidx[k]:req[i]+=b
        histo[k]=0;return False
    return rec(0)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('archive');ap.add_argument('--dump');args=ap.parse_args()
    path=Path(args.archive)
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    rows={};indices={};missing=set();f333=chart(raw,3,33,'T3',(-1,-1,-1));assert f333;tri333={str(i):231*x for i,x in f333.items()}
    for t in top:
        keys=Counter(colored(t,v) for v in product((-2,1),repeat=len(labels(t))))
        for v,mult in keys.items():
            c=chart(raw,4,54,t,v)
            if c is None:missing.add(tint(t,v));continue
            indices[tint(t,v)]={str(i):mult*cnt[t]*z for i,z in c.items()}
    pairs=list(combinations(range(5),2));ct=Counter();tot=Counter(); seen=Counter()
    for m in range(6):
        perms=[p for p in permutations(range(5)) if all((p[i]<m)==(i<m) for i in range(5))];remaining=set(range(1024))
        while remaining:
            b=min(remaining);rem={sum(((b>>pairs.index(tuple(sorted((p[i],p[j])))))&1)<<k for k,(i,j) in enumerate(pairs)) for p in perms};remaining-=rem;seen[m]+=1
            if not shape(b,m,False):continue
            tot[m]+=1;z=shape(b,m,True)
            if not z:continue
            adj,Ep,Em=z;ct[m]+=1;v=[-2]*m+[1]*(5-m);hh=Counter()
            for k in [2,3]:
                for s in combinations(range(5),k):
                    a=[[int(y in adj[x]) for y in s] for x in s];tt,ix=slots(a); vv=colored(tt,tuple(v[s[j]] for j in ix));hh[tint(tt,vv)]+=1
            assert not (set(hh)&missing) and sum(hh.values())==20
            rows[f'{m}.{b}']={'m':m,'p_edges':len(Ep),'m_edges':len(Em),'tickets':dict(sorted(hh.items()))}
    out={'rows':rows,'ordered_atlas_prices':indices,'T333':tri333,'missing_proved_empty':sorted(missing)}
    if args.dump:Path(args.dump).write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
    print('PASS', 'all unlabeled', sorted(seen.items()),'internal',sorted(tot.items()),'joint exterior',sorted(ct.items()),'banks',len(indices),'333 triangles',tri333)
if __name__=='__main__':main()
