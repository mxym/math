from itertools import product,combinations
from collections import Counter,defaultdict
def side(t):
    V=lambda i,b:2*(i%5)+(b^(t*(i//5%2)))
    base={frozenset((V(i,0),V(i,1))) for i in range(5)}|{frozenset((V(i,b),V(i+1,b))) for i in range(5) for b in (0,1)}
    chord=[frozenset((V(i,b),V(i+2,b))) for i in range(5) for b in (0,1)]
    for mask in range(1024):
        ch={chord[j] for j in range(10) if mask>>j&1}
        if len(ch)>4:continue
        dg=[sum(i in h for h in ch) for i in range(10)]
        e=base|ch;A=[{x for x in range(10) if frozenset((x,i))in e}for i in range(10)]
        if any(len(A[i]&A[j])>2-(j in A[i]) for i,j in combinations(range(10),2)):continue
        yield tuple((mask>>(2*i)&3).bit_count()for i in range(5)),A,dg,mask
def flips(row,col):
    return [x for x in range(16)if [sum(x>>(2*i+j)&1 for j in range(2))for i in range(2)]==row and [sum(x>>(2*i+j)&1 for i in range(2))for j in range(2)]==col]
def boards(t,w):
    D=defaultdict(list)
    for p,B,d,m in side(w):D[p].append((B,d,m))
    for p,A,c,m in side(t):
        for B,d,n in D[p]:
            T=[flips(c[2*i:2*i+2],d[2*i:2*i+2])for i in range(5)]
            for g in product(*T):
                G=[s.copy()for s in A]+[{i+10 for i in s}for s in B]
                for i,h in enumerate(g):
                    for a,b in product(range(2),repeat=2):
                        if h>>(2*a+b)&1:G[2*i+a].add(10+2*i+b);G[10+2*i+b].add(2*i+a)
                if any(len(G[i]&G[j])>2-(j in G[i])for i,j in combinations(range(20),2)):continue
                r=sum(x==2 for x in c+d)
                if 3*sum(p)+r>14:continue
                yield (t,w,m,n,g),G,r,sum(p)
def rootwords(G):
    piv=[(2*(i//2),2*(i//2)+1)if i%2==0 else (10+2*((i-5)//2%5),11+2*((i-5)//2%5))for i in range(10)]
    field=[]
    for x in range(20):
        W=[]
        for val in (-1,0,1):
            a=[val]
            for p in piv:a.append(3*(x in p)-len(G[x]&set(p))-a[-1])
            if a[-1]==a[0]and all(abs(v)<=1 for v in a)and all(a[i]==a[i+1]==1 for i,p in enumerate(piv)if x in p):W.append(a[:-1])
        if len(W)!=1:return
        field.append(W[0])
    return piv,field
def can(a):
    t,w,m,n,g=a
    def vert(k,b,tw,shift,d,z):
        return (d*k+shift)%5,b^z^(((d*k+shift)//5%2)*tw)
    def trans(mask,tw,shift,d,z):
        out=0
        for k in range(5):
            for b in (0,1):
                if not mask>>(2*k+b)&1:continue
                newk,newb=vert(k if d==1 else k+2,b,tw,shift,d,z)
                out|=1<<(2*newk+newb)
        return out
    outs=[]
    for sw in ([0,1]if t==w else [0]):
        # Exchange limbs and rotate the pivots by 5, preserves indexing.
        for s,d,x,y in product(range(5),[-1,1],range(2),range(2)):
            mm=trans(m,t,s,d,x);nn=trans(n,w,s,d,y);gg=[0]*5
            for k,f in enumerate(g):
                for i,j in product(range(2),repeat=2):
                    if f>>(2*i+j)&1:
                        k2,i2=vert(k,i,t,s,d,x);k3,j2=vert(k,j,w,s,d,y)
                        gg[k2]|=1<<(2*(j2 if sw else i2)+(i2 if sw else j2))
            outs.append((t,w,nn if sw else mm,mm if sw else nn,tuple(gg)))
    return min(outs)
def panels():
    seen=set()
    for t,w in [(0,0),(0,1),(1,1)]:
        for a,G,r,c in boards(t,w):
            k=can(a)
            if k not in seen:
                seen.add(k)
                yield a,G,r,c
def extend(a,G,r,c):
    piv,WW=rootwords(G); F=WW
    rows={};rhs=[]; cols=[]; defs=[]
    def row(k,b):
        rows[k]=len(rhs);rhs.append(b)
        assert b>=0 or k[0] in ('Y','dot')
    row(('sum',),79)
    for i in range(20):row(('d',i),14-len(G[i]))
    for i,j in combinations(range(20),2):row(('p',i,j),2-(j in G[i])-len(G[i]&G[j]))
    for u,j in product(range(20),range(10)):row(('Y',u,j),-2-4*F[u][j]-sum(F[v][j]for v in G[u]))
    for j in range(10):
        row(('P',j),7-sum(z[j]==1 for z in F));row(('N',j),18-sum(z[j]==-1 for z in F))
        for k in range(j+1,10):
            dist=min(k-j,10+j-k)
            m=sum(x in G[y]for x in piv[j] for y in piv[(j+4)%10]) if dist==5 else 0
            val=[25,-7,-3,7,-3,7-7*m][dist]
            row(('dot',j,k),val-sum(z[j]*z[k]for z in F))
    ind=[(tuple(p),set(p)) for p in piv]
    for hh in range(4):
        def possible(l,st):
            return [T for T in combinations(st,hh)if all(rhs[rows['p',i,j]] for i,j in combinations(T,2))]
        for u,v in product(possible(0,range(10)),possible(1,range(10,20))):
            S=u+v; s=set(S)
            if any(not rhs[rows['p',i,j]]for i,j in product(u,v)):continue
            h=[len(s&pp)for p,pp in ind]
            if any(h[k]+h[(k+1)%10]+h[(k+2)%10]>2 for k in range(10)):continue
            for b in (-1,0,1):
                W=[b]
                for h0 in h:W.append(-W[-1]-h0)
                if W[-1]!=W[0] or any(abs(z)>1 for z in W):continue
                W=W[:-1]
                if any(z*W[(i+3)%10]<0 for i,z in enumerate(W)):continue
                if any(z==1 and any(F[x][k]==1 for x in S) for k,z in enumerate(W)):continue
                co=[(rows['sum',],1)]+[(rows['d',x],1)for x in S]+[(rows['p',x,y],1)for x,y in combinations(S,2)]
                for k,z in enumerate(W):
                    if not z:continue
                    co.append((rows['P'if z>0 else'N',k],1))
                    co.extend((rows['Y',x,k],z) for x in S)
                    co.extend((rows['dot',k,l],z*W[l]) for l in range(k+1,10)if W[l])
                cols.append(co);defs.append([S,W])
    return cols,rhs,list(rows)

import json
prices=json.loads(r'''{"2":{"58":-1},"3":{"58":-1},"4":{"32":2,"50":-1,"51":3,"57":2,"65":2,"69":2,"82":3,"86":2,"98":2,"102":3,"113":2,"117":2,"127":3,"128":-1,"131":2,"140":2,"145":-5,"147":-1,"152":1,"157":1,"163":1,"210":-1,"215":-2,"274":2,"303":1,"307":1,"318":-1,"320":-1,"325":-1,"374":-1,"379":1,"381":-1,"425":2,"426":-2,"427":1,"431":3,"437":1,"439":2,"443":-1,"446":2,"448":1,"452":2,"454":1,"461":1,"465":4,"473":-1},"5":{"32":7,"38":10,"51":21,"57":12,"69":-4,"70":25,"81":-2,"82":13,"85":4,"98":-3,"103":21,"112":15,"117":-6,"128":4,"131":21,"139":19,"140":-1,"146":15,"152":22,"157":13,"215":-6,"218":7,"220":9,"226":-6,"232":4,"247":-2,"250":-21,"271":-15,"275":11,"289":1,"292":7,"295":-10,"305":2,"306":-3,"311":2,"315":2,"320":-1,"321":-10,"337":3,"341":9,"342":-7,"345":-15,"376":-21,"380":7,"384":6,"400":-6,"401":-4,"406":11,"418":3,"419":-15,"427":6,"431":7,"436":-21,"440":-21,"448":4,"453":-15,"454":5},"6":{"38":3,"51":3,"57":3,"69":1,"82":3,"85":-1,"86":2,"98":1,"102":2,"113":1,"116":-1,"117":1,"127":1,"131":3,"140":1,"146":2,"147":-2,"152":3,"157":2,"219":-1,"225":3,"230":-1,"254":-1,"259":1,"262":1,"292":1,"296":2,"308":-1,"314":-1,"318":-1,"330":2,"354":1,"362":-1,"367":1,"391":3,"396":-1,"397":1,"414":1,"418":1,"420":1,"427":2,"431":1,"435":1,"448":2,"452":2,"454":1,"465":2},"9":{"58":-1},"10":{"58":-1},"11":{"32":1,"51":1,"69":1,"82":1,"86":1,"98":1,"102":1,"113":1,"120":-1,"127":1,"140":1,"145":-2,"152":1,"157":1,"205":-1,"210":-1,"313":-1,"320":-1,"379":1,"386":-1,"396":-1,"398":-1,"425":1,"427":1,"431":1,"439":1,"452":2,"465":1,"466":-1},"12":{"58":-1,"128":1,"139":1,"196":-1,"315":1,"454":1},"13":{"51":1,"69":1,"98":1,"102":1,"108":1,"113":1,"116":-1,"140":1,"152":1,"230":-1,"250":-1,"254":-1,"301":1,"315":4,"340":1,"354":1,"367":1,"381":1,"396":-1,"406":2,"416":2,"418":1,"420":1,"427":1,"435":1,"448":1,"452":1,"454":1,"460":-1,"461":1},"16":{"58":-1},"17":{"58":-1},"19":{"297":1,"329":1,"467":1},"20":{"210":-1,"224":1,"403":1},"21":{"143":1,"145":1,"428":-1},"22":{"144":1,"172":1,"428":-1},"23":{"32":1,"65":1,"117":1,"140":1,"223":-1,"328":-1,"425":1,"430":-1,"445":-1,"465":1}}''')
branches=json.loads(r'''{"81":{"21":-1,"33":-1,"220":1,"342":-1},"82":{"58":-1,"65":1,"354":-1},"83":{"58":-1,"82":1,"235":1,"325":-1},"84":{"58":-1,"86":1,"250":1,"354":-1},"85":{"21":-1,"51":1,"220":1,"341":1},"86":{"21":-1,"51":1,"220":1,"341":1},"87":{"21":-8,"32":2,"38":3,"65":4,"69":2,"73":1,"82":3,"84":-4,"86":2,"90":3,"98":4,"117":3,"120":-1,"127":2,"140":2,"145":-2,"147":3,"152":5,"174":-3,"194":6,"196":10,"205":-4,"210":-5,"220":6,"223":5,"226":-2,"228":-2,"244":-1,"262":3,"291":-5,"298":-3,"313":-3,"314":1,"321":-3,"343":-4,"350":6,"378":-5,"386":-2,"391":-7,"393":-8,"394":1,"403":1,"418":5,"425":6,"427":3,"429":1,"431":10,"439":2,"446":3,"452":6,"456":1,"461":2,"465":6},"88":{"21":-2,"56":1,"145":-1,"166":-1,"196":1,"205":-1,"210":-1,"220":2,"226":-1,"228":-1,"398":-1,"401":-1,"406":1,"418":1,"431":1,"465":1},"89":{"58":-1,"86":1,"250":1,"354":-1},"90":{"58":-1,"69":1,"86":1,"196":-1},"91":{"22":2,"127":4,"140":4,"145":-4,"147":2,"152":2,"166":-2,"183":4,"205":-2,"291":-2,"308":2,"313":-2,"321":-2,"362":-1,"364":-2,"371":2,"378":-4,"384":4,"391":-4,"393":-4,"424":-1,"425":3,"429":2,"431":2,"446":4,"448":2,"465":4},"92":{"32":1,"51":1,"56":1,"91":-3,"120":-4,"127":3,"134":-2,"140":3,"145":-4,"152":2,"183":2,"204":2,"205":-5,"218":-1,"226":-1,"291":-2,"296":-2,"308":2,"354":-4,"357":-2,"362":-1,"364":-8,"371":1,"374":-5,"376":-5,"378":-3,"384":3,"393":-1,"396":2,"424":-1,"429":1,"431":2,"435":5,"446":3,"452":2,"456":1,"461":1,"465":3},"543":{"58":-1,"65":1,"354":-1},"544":{"32":1,"51":1,"120":-1,"127":1,"140":1,"205":-1,"418":1,"431":1},"545":{"69":1,"86":1,"91":1,"183":1,"391":-1,"393":-1,"397":-1,"418":1,"425":1,"431":1,"437":1}}''')
def check(z,cols,b,consume=None):
    yy={int(k):v for k,v in z.items()}
    def val(x): return sum(yy.get(i,0)*j for i,j in x)
    need=sum(yy.get(i,0)*x for i,x in enumerate(b))-(val(cols[consume]) if consume is not None else 0)
    assert need<0 and all(val(v)>=0 for v in cols)
    return need
raw=Counter()
for t,w in [(0,0),(0,1),(1,1)]:
    originals={a for a,G,r,c in boards(t,w)}
    assert all(can(a) in originals for a in originals)
    for a in originals:raw[t,w]+=1
assert raw=={(0,0):101,(0,1):101,(1,1):181}
tot=Counter(); strict=[]; size=0
for i,(a,G,r,c) in enumerate(panels()):
    assert r==0
    tot[c]+=1
    if c<2:continue
    cols,b,rows=extend(a,G,r,c)
    size+=len(cols)
    if i==18:
        k=rows.index(('p',0,2))
        assert b[k]==1
        ticket={key:dict(v).get(k,0)for key,v in enumerate(cols) if dict(v).get(k,0)}
        assert len(ticket)==15 and set(ticket)==set(map(int,branches)) and set(ticket.values())=={1}
        for n in ticket:strict.append(check(branches[str(n)],cols,b,n))
    else:strict.append(check(prices[str(i)],cols,b))
assert tot=={0:3,1:3,2:15,3:3} and len(strict)==32
print('core decks:',raw,'; quotient by chord count:',tot)
print('17 faces + 15 integral unit-row branches; columns',size,'; strict RHS range:',min(strict),max(strict))
print('PASS: Every actual ten-cycle has at most one extra chord per five-rung ladder.')

good=[]
for middle in product(range(3),repeat=5):
    h=(2,0,0,*middle,0,0)
    if not h[3] or not h[7] or sum(h[::2])!=sum(h[1::2]):continue
    if any(sum(h[(i+j)%10] for j in range(3))>2 for i in range(10)):continue
    for v in (-1,0,1):
        w=[v]
        for z in h:w.append(-z-w[-1])
        if w[-1]==v and all(abs(x)<=1 for x in w) and all(w[i]*w[(i+3)%10]>=0 for i in range(10)):good.append((h,tuple(w[:-1])))
assert good==[((2,0,0,1,0,0,0,1,0,0),(-1,-1,1,-1,0,0,0,0,-1,1))]
for tw in (0,1):
    for p,A,dg,_ in side(tw):
        if sum(p) not in (0,1):continue
        Z={i for i in range(10) if not dg[i]}
        seen={min(Z)}
        while True:
            nxt=seen|{y for x in seen for y in A[x] if y in Z}
            if nxt==seen:break
            seen=nxt
        assert seen==Z
        assert all(len(A[j]&Z)==3 for j in range(10) if j not in Z)
        assert all(not A[2*i]&A[2*i+1] for i in range(5))
print('Single outer apex word and inverse zero-components: PASS.')
