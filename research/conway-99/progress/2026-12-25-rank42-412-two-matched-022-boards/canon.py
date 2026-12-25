from cores import *

from functools import cache



@cache
def lifts(k):
 c,Y,Z=BO[k];res=[]
 for flip0 in (False,True):
  cc=flip(c) if flip0 else c; yy=Z if flip0 else Y;zz=Y if flip0 else Z
  for ai,bi in product(range(8),repeat=2):
   jj=d8[bi];new=tuple(tr[ai][cc[jj[i]]]for i in range(4));
   if new!=c:continue
   y0=tuple(tr[ai][t]for t in yy);z0=tuple(tr[bi][t]for t in zz)
   if sorted(y0)!=list(Y)or sorted(z0)!=list(Z):continue
   def perm0(v,s):
    base=tuple(sorted(range(7),key=v.__getitem__));G=[[i for i in range(7)if s[i]==a]for a in sorted(set(s))];pp=[]
    for u in product(*(permutations(g)for g in G)):pp.append(tuple(base[i]for a in u for i in a))
    return pp
   for yr,zr in product(perm0(y0,Y),perm0(z0,Z)):res.append((flip0,yr,zr))
 return res
BO=[]
for line in (D/'block22.in').read_text().splitlines()[1:]:
 y=list(map(int,line.split()));BO.append(tuple(tuple(x)for x in (y[1:5],y[5:12],y[12:19])))
@cache
def btrans(yr,b):return sum((b>>o&1)<<i for i,o in enumerate(yr))
def canon(k,d):
 dt=tuple(sum((r>>j&1)<<i for i,r in enumerate(d))for j in range(7));return min(tuple(btrans(yp,(dt if fl else d)[i])for i in zp)for fl,yp,zp in lifts(k))

if __name__=='__main__':
    store=defaultdict(set);counts=Counter()
    for l in (D/'out.txt').read_text().splitlines():
        k,*d=map(int,l.split()); store[k].add(canon(k,tuple(d)));counts[k]+=1
    assert len(store)==115 and len(BO)==147 and sum(counts.values())==7406
    assert sum(map(len,store.values()))==5196
    print('PASS 147 full partials; 115 with a fill; 7406 double-lex candidates; 5196 exact classes up to relabeling and shore exchange')
    with (D/'boards.txt').open('w') as f:
        for k,ls in sorted(store.items()):
            for d in sorted(ls):print(k,*d,file=f)
