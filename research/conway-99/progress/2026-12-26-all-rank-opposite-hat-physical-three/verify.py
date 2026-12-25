"""Actual opposite-hat near-site embeddings, spectral-rank-free. Python 3, no dependencies."""
from itertools import combinations,permutations
from collections import Counter
from functools import lru_cache
R=[53,77,83,106,154,166,169,212]
def canonical(rows):
    return min(tuple(sorted(sum((x>>j&1)<<i for i,j in enumerate(p)) for x in rows))
               for p in permutations(range(4)))
def patterns():
    have=set()
    for rows in (R,[sum(((r>>i)&1)<<j for j,r in enumerate(R))for i in range(8)]):
        for k,row in enumerate(rows):
            for h in range(8):
                if row>>h&1:continue
                a=[i for i in range(8)if rows[i]>>h&1]; b=[j for j in range(8)if row>>j&1]
                have.add(canonical([sum((rows[i]>>j&1)<<s for s,j in enumerate(b))for i in a]))
    assert have=={(1,2,5,12),(1,3,6,12),(1,6,10,12),(1,2,5,10)}
    table=bytearray(65536)
    for t in have:
        for p in permutations(t):
            for q in permutations(range(4)):
                m=sum((x>>j&1)<<(4*i+k)for i,x in enumerate(p)for k,j in enumerate(q))
                table[m]=1
    return table
TYPES=[]
for n in range(1,17):
    for start in ('AB' if n%2 else 'A'):
        a=(n+1)//2 if start=='A' else n//2
        TYPES.append((start,n,a,n-a))
    if n>=6 and n%2==0:TYPES.append(('cycle',n,n//2,n//2))
def graphs(a=0,b=0,lo=0,types=()):
    if a==b==8:
        g=[0]*8; la=lb=0
        for i in types:
            k,n,na,nb=TYPES[i];word=[]
            for j in range(n):
                if (k!='B')==(j%2==0):word.append((0,la));la+=1
                else:word.append((1,lb));lb+=1
            for (sg,x),(_,y) in zip(word,word[1:]+(word[:1]if k=='cycle' else [])):
                if sg:x,y=y,x
                g[x]|=1<<y
        yield g
        return
    for i in range(lo,len(TYPES)):
        _,n,na,nb=TYPES[i]
        if a+na<=8 and b+nb<=8:yield from graphs(a+na,b+nb,i,types+(i,))
AB=list(combinations(range(8),4));MASK=[sum(1<<i for i in a)for a in AB]
PACK=[[sum((x>>j&1)<<i for i,j in enumerate(b))for x in range(256)]for b in AB]
def cross(g,a,b):
    return any(x&b for i,x in enumerate(g)if a>>i&1)
def subsets(E,n,ix,acc):
    if len(acc)==n:yield acc;return
    while ix.bit_count()+len(acc)>=n:
        one=ix&-ix;i=one.bit_length()-1;ix^=one
        yield from subsets(E,n,ix&E[i],acc+(i,))
def match_ok(edges,mask,k):
    if k==0:return True
    return any(not(e&mask) and match_ok(edges[j+1:],mask|e,k-1)for j,e in enumerate(edges))
def main():
    exact=patterns();ng=0;raw=Counter();out=Counter();near=Counter();fivefree=Counter()
    for g in graphs():
        if sum(x.bit_count()<2 for x in g)<2 or sum(x.bit_count()for x in g)<6:continue
        ng+=1; cols=[sum((x>>j&1)<<i for i,x in enumerate(g))for j in range(8)]
        X=[]
        for ix,b in enumerate(MASK):
            wr=[PACK[ix][v]for v in g]
            for a,(i,j,k,l)in zip(MASK,AB):
                if exact[wr[i]|wr[j]<<4|wr[k]<<8|wr[l]<<12] and not cross(g,a^255,b):
                    X.append((a,b))
        E=[0]*len(X)
        for i,(a,b)in enumerate(X):
            for j,(c,d)in enumerate(X[:i]):
                l=a&c;r=b&d;u=l.bit_count();v=r.bit_count()
                if max(u,v)>2:continue
                if (u,v)==(2,2):
                    if sum((r&x).bit_count()for h,x in enumerate(g)if l>>h&1)!=3:continue
                    if cross(g,a&~c,d&~b)or cross(g,c&~a,b&~d):continue
                E[i]|=1<<j;E[j]|=1<<i
        for n in (3,4):
            for inds in subsets(E,n,(1<<len(X))-1,()):
                ss=[X[i]for i in inds];raw[n]+=1;U=0;CM=255
                for a,b in ss:U|=a;CM&=b
                def permitted(side,G):
                    return [(1<<x)|(1<<y)for x,y in combinations(range(8),2)
                            if not G[x]&G[y] and all(not(m[side]>>x&1 and m[side]>>y&1)for m in ss)]
                ae=permitted(0,g);be=permitted(1,cols)
                if not any(all(g[k].bit_count()==2-int(k in (i,j))for k in range(8)if U>>k&1)
                           and match_ok(ae,(1<<i)|(1<<j),1)
                           for i,j in combinations([k for k in range(8)if g[k].bit_count()<=1],2)):continue
                if not any(match_ok(be,sum(1<<i for i in ins),3-len(ins))
                           for l in range(3)for ins in combinations([i for i in range(8)if CM>>i&1 and cols[i].bit_count()<=1],l)):continue
                out[n]+=1
                if n==3:
                    z=[((a&c).bit_count(),(b&d).bit_count())for (a,b),(c,d)in combinations(ss,2)];j=z.count((2,2));near[j]+=1
                    if (2,1)not in z and (1,2)not in z:fivefree[j]+=1
    assert ng==562 and raw=={3:214,4:17} and out=={3:104}
    assert near=={1:24,2:80} and fivefree=={2:48}
    print('PASS 4 C8 charts, 562 marked host graph shapes, triples 214 to 104 (24 single, 80 double forced radius ten); fours 17 to zero; if angle five is absent 48 triples all double.')
if __name__=='__main__':main()
