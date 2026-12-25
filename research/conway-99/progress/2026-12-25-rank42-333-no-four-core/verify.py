"""Strict last-board certificate, no solver or nonstandard package."""
from pathlib import Path
from itertools import product,permutations,combinations as pairs,combinations_with_replacement as cr
from collections import Counter
import json
D=Path(__file__).parent
read=lambda f:[json.loads(z)for z in (D/f).read_text().splitlines()]
P=list(pairs(range(4),2));sizes=[2,3,3,3,3,2]
# cells: core edge ends, other 15, outside uncovered heights 2..6, four single mark labels, six unordered pairs.
hpool=(0,3,24,7,0)
n=(2,15,*hpool,8,8,8,8,*sizes)
assert sum(n)==99 and len(n)==17
def original_columns():
    old=(17,34,8,8,8,8,*sizes)
    for w in range(len(old)):
        weights=([1]*4 if w==0 else [0]*4 if w==1 else [int(i==w-2)for i in range(4)]if w<6 else [int(i in P[w-6])for i in range(4)])
        for hk in range(7):
            if w==0 and hk>1:continue
            if w==1 and (not 2<=hk<=6 or not hpool[hk-2]):continue
            if w>=2 and hk!=2:continue
            for xx in product(*(range(a+1)for a in sizes)):
                s=[6-4*weights[i]-hk-sum(x for x,ab in zip(xx,P)if i in ab)for i in range(4)]
                oo=14-hk-sum(s)-sum(xx);h0=(hk,oo,*s,*xx)
                if not all(0<=z<=y-(j==w)for j,(z,y)in enumerate(zip(h0,old))):continue
                for he in range(min(2,hk)+1):
                    if w==0 and he!=hk:continue
                    v=34+12*(w==0)-hk-he-2*(sum(s)+sum(xx))
                    for o3 in range(hpool[1]+1):
                        # only heights 3,4,5 occur; total and first moment determine o4,o5.
                        o5=v-4*oo+o3;o4=oo-o3-o5
                        oc=(0,o3,o4,o5,0)
                        if not all(0<=z<=y-(w==1 and hk==j+2)for j,(z,y)in enumerate(zip(oc,hpool))):continue
                        wnew=(0 if hk else 1)if w==0 else hk if w==1 else w+5
                        yield wnew,(he,hk-he,*oc,*s,*xx)
base=list(original_columns());assert len(base)==1847==len(set(base))
def mark(w,h):return sum(h[11:])if w>=11 else 0
def subset(U):
    return [(w,h)for w,h in base if h[3]<=2 and (mark(w,h)==0 or(mark(w,h)==1 and h[3]==2 and h[0]==0 and h[5]==0))and(U!=6 or mark(w,h)==1 or h[3]<=1)]
def chart(U=None,eh=None):
    tags=[('n',i)for i in range(17)]+[('e',i,j)for i,j in pairs(range(17),2)]+[('s',i,j)for i,j in cr(range(17),2)]
    rhs=[n[i]for i in range(17)]+[0]*136+[12*(i==j)*n[i]+2*n[i]*n[j]for i,j in cr(range(17),2)]
    if U is not None:tags.append(('U',));rhs.append(U)
    if eh is not None:tags.append(('E',));rhs.append(2*eh)
    return tags,rhs
def basevalue(tag,w,h):
    a=tag[0]
    if a=='U':return mark(w,h)
    if a=='E':return h[3]if w==3 else 0
    i=tag[1]
    if a=='n':return int(i==w)
    j=tag[2]
    if a=='e':return (w==i)*h[j]-(w==j)*h[i]
    assert a=='s';return h[i]*h[j]+(w==i)*h[j]
def certificate(d,ts,values,rhs):
    assert all(0<=idx<len(ts)for idx,c in d['w'])
    weighted=[(ts[i],c)for i,c in d['w']]
    assert sum(c*rhs[i]for i,c in d['w'])==d['rhs']<0
    z=values(weighted);assert len(z)==d['cols']and min(z)==d['lo']>=0
for d in read('pre.jsonl'):
    if d['type']=='U':
        assert d['m']in(0,2);cc=base;ts,bb=chart(d['m'])
    else:
        assert d['type']=='Hedge';cc=subset(4);ts,bb=chart(4,2)
    certificate(d,ts,lambda coeff:[sum(c*basevalue(t,w,h)for t,c in coeff)for w,h in cc],bb)
pd=read('pre.jsonl');assert [(d['type'],d.get('m'))for d in pd]==[('U',0),('U',2),('Hedge',None)]
print('2 low-U and 1 two-edge H3 exclusions PASS')
# Generate the physical source domain independently and take the complete quotient by legitimate label renamings.
gp=[z for z in permutations(range(4))if z[0]//2==z[1]//2]
def shape_ky(bs,ee):
    opt=[]
    for pm in gp:
        im=[P.index(tuple(sorted(pm[x]for x in ab)))for ab in P]
        for qm in permutations(range(3)):
            if ee and set(qm[:2])!={0,1}:continue
            opt.append(tuple(sorted(tuple(sorted((im[x],qm[v])for x,v in bond)) for bond in bs)))
    return min(opt)
def domain(r,ee):
    E=[((i,a),(5-i,b))for i in range(3)for a in range(3)for b in range(3)if a!=b]
    S=set()
    for bs in cr(E,r):
        ct=Counter(j for bond in bs for x,j in bond);cb=Counter(x for bond in bs for x,j in bond)
        if any(k>sizes[i]for i,k in cb.items()):continue
        if any(k>2-int(ee and j==2)for j,k in ct.items()):continue
        S.add(shape_ky(bs,ee))
    return S
def board(bs,ee):
    S=3+2*len(bs);G=[[0]*S for _ in range(S)];cells=[3]*3
    G[0][1]=G[1][0]=ee
    for i,edge in enumerate(bs):
        k=3+2*i;G[k][k+1]=G[k+1][k]=1
        for j,(p,z)in enumerate(edge):
            cells.append(11+p)
            for a in range(3):
                if a!=z:G[a][k+j]=G[k+j][a]=1
    return cells,[tuple(x)for x in G]
local=0;farkas=0;allcols=0
for r,ee,how in [(3,0,9),(2,1,13),(2,0,12)]:
    recs=read(f'r{r}{ee}.jsonl');expect=domain(r,ee)
    assert len(recs)==len(expect)==how
    source=subset(2*r)
    for ii,d in enumerate(recs):
        bs=tuple(tuple(tuple(x)for x in ed)for ed in d['shape'])
        assert bs==shape_ky(bs,ee)and bs in expect;expect.remove(bs)
        cells,G=board(bs,ee);S=len(G)
        budget={(a,b):2-G[a][b]-sum(x*y for x,y in zip(G[a],G[b]))for a,b in pairs(range(S),2)}
        if min(budget.values())<0:assert d.get('local')is True;local+=1;continue
        assert not d.get('local')
        def physical(mask):return tuple(sum(v for a,v in enumerate(mask)if cells[a]==j)for j in range(17))
        exterior=[]
        for mask in product(range(2),repeat=S):
            if any(sum(x*y for x,y in zip(mask,G[a]))>2-mask[a]for a in range(S)):continue
            if any(mask[a]and mask[b]and not cap for (a,b),cap in budget.items()):continue
            exterior.append((mask,physical(mask)))
        actual=[(G[a],physical(G[a]))for a in range(S)]
        baseT,R=chart(2*r,ee);ts=list(baseT)
        for a in range(S):
            ts.append(('p',a));R.append(1)
            for j in range(17):
                ts.extend([('r',a,j),('v',a,j)])
                R.extend([0,12*(cells[a]==j)+2*n[j]])
        for a,b in pairs(range(S),2):ts.append(('m',a,b));R.append(2-G[a][b])
        def vals(W):
            bb=[(tt,c)for tt,c in W if tt[0]in ('n','e','s','U','E')];ff=[(tt,c)for tt,c in W if tt[0] not in ('n','e','s','U','E')]
            def dscore(mode,w,h,mask):
                z=0
                for t,c in ff:
                    tag,a=t[:2]
                    if tag=='p':v=int(a==mode)
                    elif tag=='m':v=mask[a]*mask[t[2]]
                    elif tag=='v':j=t[2];v=mask[a]*(h[j]+(w==j))
                    else:j=t[2];assert tag=='r';v=(w==j)*mask[a]-(mode==a)*h[j]
                    z+=c*v
                return z
            ret=[]
            for w,h in source:
                q=mark(w,h);z=sum(c*basevalue(t,w,h)for t,c in bb)
                if q or w==3:
                    for a,(mask,ct)in enumerate(actual):
                        if cells[a]==w and ct[3]==h[3]and all(i<=j for i,j in zip(ct,h))and(not q or sum(ct[11:])==sum(h[11:])):ret.append(z+dscore(a,w,h,mask))
                else:
                    for mask,ct in exterior:
                        if h[3]==ct[3]and all(i<=j for i,j in zip(ct,h))and(w<11 or not any(mask[3:])):ret.append(z+dscore(-1,w,h,mask))
            return ret
        certificate(d,ts,vals,R);farkas+=1;allcols+=d['cols']
    assert not expect
    print('named boards',r,ee,how,'PASS',flush=True)
assert local+farkas==34
print('PASS all four-core configurations impossible:',local,'immediate board exclusions,',farkas,'integer Farkas certificates,',allcols,'eligible named columns. At most three 333 marks per 17-core.')
