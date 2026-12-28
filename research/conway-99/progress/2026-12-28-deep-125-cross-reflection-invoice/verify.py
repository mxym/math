"""All 144 relative six-neighbor sign ledgers and all 209 wing submatchings."""
from itertools import product, combinations, permutations
from collections import Counter
P=range(99); Q=range(4); E=(8,9)
L=[list(range(11+10*r,21+10*r)) for r in Q]
B=[list(range(51+4*r,55+4*r)) for r in range(2)]
adj={r:{(r-1)%4,(r+1)%4,4+r,4+(r-1)%4}|set(L[r]) for r in Q}
adj.update({8+i:{9-i,10}|set(B[i])|{L[r][2*i+j] for r in Q for j in range(2)} for i in range(2)})
assert all(len(x)==14 for x in adj.values())
d={r:tuple(3*(r==u)-int(u in adj[r]) for u in P) for r in adj}
def signs(b,choice,blind):
    pc={0,3} if b else {0,1}; nc=set(Q)-pc; cp,cn=(7,5) if b else (4,6)
    pos={8,9,cn}|pc|{L[r][choice[r]] for r in nc}
    neg={10,cp}|nc|{i for r in pc for i in L[r][:4]}|{L[r][choice[r]] for r in pc}|set(blind[0]+blind[1])
    assert len(pos)==7 and len(neg)==18 and not pos&neg
    return [int(v in pos)-int(v in neg) for v in P]
def norm(s):return sum(x*x for x in s)
def edged(s):return any(s[r] and any(s[u]==s[r] for u in adj[r]) for r in adj)
mates=[tuple(zip(i,j)) for n in range(5) for i in combinations(B[0],n) for j in permutations(B[1],n)]
assert len(mates)==209
hist=Counter(); both_independent=Counter(); w18=Counter()
for w,l,r in product(range(16),range(3),range(3)):
    a=signs(0,[4]*4,[x[:2] for x in B])
    b=signs(1,[4+((w>>q)&1) for q in Q],[x[:n]+x[2:4-n] for x,n in zip(B,(l,r))])
    DE=[sum(d[t][u] for t in E) for u in P]
    G=[a[i]-b[i]-d[1][i]+d[3][i] for i in P]
    K=[a[i]+b[i]-DE[i]-d[0][i]+d[2][i] for i in P]
    assert set(G)==set(K)=={-1,0,1} and not any(x*y for x,y in zip(G,K))
    assert not sum(G) and not sum(K) and norm(G)+norm(K)==36
    assert tuple(G[:4])==(0,-1,0,1) and tuple(K[:4])==(-1,0,1,0)
    g,k=sorted((G,K),key=norm); n=norm(g);hist[n]+=1
    if n<14:continue
    assert n in (14,16,18)
    ws=(a,[DE[i]-a[i] for i in P],b,[DE[i]-b[i] for i in P])
    edges=((0,1),(2,3),(0,3),(1,2))
    for z,(u,v) in zip(ws,edges):
        follow=[d[u][i]+d[v][i]-z[i] for i in P]
        assert {i for i in P if follow[i]==1}=={u,v,10}|{i for row in B for i in row if z[i]==-1}
        assert norm(follow)==25
    if n==14:
        if edged(g) or any(not g[v] and sum(g[u]==1 for u in adj[v])>1 for v in adj):continue
        assert all(sum(g[u]==1 for u in row)==sum(g[u]==-1 for u in row)==1 for row in B)
    if n==18 and not edged(g) and not edged(k):w18[(w,l,r)]+=1
    if edged(g) or edged(k):continue
    for M in mates:
        if any(s[i] and s[i]==s[j] for s in (g,k) for i,j in M):continue
        js=[tuple(e for e in M if z[e[0]]==z[e[1]]==-1) for z in ws]
        if any(len(x)!=1 for x in js):continue
        assert n==18 and len(M)==len(set(js))==4
        both_independent[(w,l,r)]+=1
assert sum(hist.values())==144
assert w18=={(15,0,2):1,(15,1,1):1,(15,2,0):1}
assert both_independent=={(15,0,2):16,(15,1,1):2,(15,2,0):16}
assert 10*10-(4*10+2)==58 and 11*11-(4*11+2)==75
assert 7*7-4*7==21 and 2*(2**2)==8
print('PASS relative norm inventory', sorted(hist.items()),'deep independent-shore four-rung ledger',sorted(both_independent.items()))
# Every *non-full* simultaneous deep lift repeats one rung. Record multiplicity and
# sign of each marked edge; the longer axis has >=2 exterior stations per sign.
repeats=Counter()
for w,l,r in product(range(16),range(3),range(3)):
    a=signs(0,[4]*4,[x[:2] for x in B]); b=signs(1,[4+((w>>q)&1) for q in Q],[x[:n]+x[2:4-n] for x,n in zip(B,(l,r))])
    de=[d[8][i]+d[9][i] for i in P]
    G=[a[i]-b[i]-d[1][i]+d[3][i] for i in P]
    K=[a[i]+b[i]-de[i]-d[0][i]+d[2][i] for i in P]
    g,s=sorted((G,K),key=norm)
    if norm(g)<14 or edged(g) or norm(g)==14 and any(not g[v] and sum(g[u]==1 for u in adj[v])>1 for v in adj): continue
    ws=[a,[de[i]-a[i] for i in P],b,[de[i]-b[i] for i in P]]
    for M in mates:
        if len(M)==4 or any(g[i] and g[i]==g[j] for i,j in M):continue
        js=[tuple(e for e in M if z[e[0]]==z[e[1]]==-1) for z in ws]
        if any(len(j)!=1 for j in js):continue
        dup=[e[0] for e,n in Counter(js).items() if n>=2]
        assert dup and all(s[i] and s[i]==s[j] for i,j in dup)
        if norm(g)==18: # the other cost-18 field cannot have that shore edge either
            continue
        blind=set(P)-set(Q)-set.union(*(adj[q] for q in Q))
        for t in (-1,1):
            H={v for v in blind if s[v]==t}
            assert len(H)>=2 and H<=set(B[0]+B[1])
        repeats[norm(g),norm(s)]+=1
assert set(repeats)=={(14,22),(16,20)}
# The Fano design is the standard point-line plane: absent opposite-shore edges
# are incidences. The two residual points and two residual lines induce K2,2.
lines=[{t,(t+1)%7,(t+3)%7} for t in range(7)]
hits=0
for x in range(7):
 for y,ell in enumerate(lines):
  if x not in ell:continue
  pts=ell-{x};other=[line for line in lines if line!=ell and x in line]
  assert len(pts)==len(other)==2 and all(p not in line for p in pts for line in other)
  hits+=1
assert hits==21
assert (10-2-4, 2*(11-2-4), hits*2)==(4,10,42)
print('PASS non-full necessary branches',sorted(repeats.items()),'within marked-field global caps: 4, 10; per Fano: 42')
# Fano short field: the four square-blind Fano vertices form its internal K2,2.
# Its two forced opposite-sign cross-wing edges never pay any of the four Js.
fano_masks=0
for w,l,r in product(range(16),range(3),range(3)):
 a=signs(0,[4]*4,[x[:2] for x in B]);b=signs(1,[4+((w>>q)&1) for q in Q],[x[:n]+x[2:4-n] for x,n in zip(B,(l,r))])
 de=[d[8][i]+d[9][i] for i in P]
 f=min(([a[i]-b[i]-d[1][i]+d[3][i] for i in P],[a[i]+b[i]-de[i]-d[0][i]+d[2][i] for i in P]),key=norm)
 if norm(f)!=14 or edged(f) or any(not f[v] and sum(f[u]==1 for u in adj[v])>1 for v in adj):continue
 ws=[a,[de[i]-a[i] for i in P],b,[de[i]-b[i] for i in P]]
 must={(i,j) for i,j in product(B[0],B[1]) if f[i]*f[j]==-1}
 assert len(must)==2 and all(not any(s[i]==s[j]==-1 for s in ws) for i,j in must)
 for M in mates:
  if not must<=set(M):continue
  if all(sum(z[i]==z[j]==-1 for i,j in M)==1 for z in ws):
   assert len(M)==4
   fano_masks+=1
assert fano_masks==2
print('PASS Fano K2,2: no non-full deep collision; 2 labelled necessary full templates, not graph realizations.')
