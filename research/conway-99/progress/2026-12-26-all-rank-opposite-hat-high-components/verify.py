"""True degree-three opposite-hat components. Standard library only."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import hashlib,sys,runpy,types
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent / 'oppnear3physical' / 'verify.py'
if path.is_dir():path=path/'verify.py'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='b7b798b15854ff6ce7048d6cd00f96a68007497753a70f9789765e5271566696'
I=types.SimpleNamespace(**runpy.run_path(str(path)))
tab=I.patterns()
def signature(G,A,B,tips):
 C=[(i>=8)*8+ (((A if i<8 else B)>>(i%8))&1)*2 + (i in tips)for i in range(16)]
 E=[[j+8 for j in range(8)if r>>j&1]for r in G]+[[i for i,r in enumerate(G)if r>>j&1]for j in range(8)]
 seen=set();components=[]
 for start in range(16):
  if start in seen:continue
  part={start};Q=[start]
  while Q:
   i=Q.pop()
   for x in E[i]:
    if x not in part:part.add(x);Q.append(x)
  seen|=part
  tips1=[x for x in part if len(E[x])<2]
  if len(part)==1:components.append((0,(C[start],)));continue
  cycle=not tips1;root=next(iter(part))if cycle else tips1[0]
  cache=[];prev=-1;i=root
  while i not in cache:
   cache.append(i);xs=[j for j in E[i]if j!=prev]
   if not xs:break
   prev,i=i,xs[0]
  w=tuple(C[j]for j in cache)
  if cycle:
   vv=[v[k:]+v[:k]for v in (w,w[::-1])for k in range(len(w))]
  else:vv=[w,w[::-1]]
  components.append((int(cycle),min(vv)))
 return tuple(sorted(components))

def models():
    marks=set();states=[];tip_hist=Counter()
    for G in I.graphs():
        if sum(r.bit_count()<2 for r in G)<2 or sum(r.bit_count()for r in G)<6:continue
        cols=[sum((r>>j&1)<<i for i,r in enumerate(G))for j in range(8)]
        X=[]
        for ib,b in enumerate(I.MASK):
            z=[I.PACK[ib][r]for r in G]
            for a,(i,j,k,l)in zip(I.MASK,I.AB):
                if tab[z[i]|z[j]<<4|z[k]<<8|z[l]<<12] and not I.cross(G,255^a,b):X.append((a,b))
        E=[0]*len(X)
        for i,(a,b)in enumerate(X):
            for j,(c,d)in enumerate(X[:i]):
                l=a&c;r=b&d
                if max(l.bit_count(),r.bit_count())>2:continue
                if l.bit_count()==r.bit_count()==2:
                    if sum((r&z).bit_count()for k,z in enumerate(G)if l>>k&1)!=3:continue
                    if I.cross(G,a&~c,d&~b)or I.cross(G,c&~a,b&~d):continue
                E[i]|=1<<j;E[j]|=1<<i
        for js in I.subsets(E,3,(1<<len(X))-1,()):
            ss=tuple(X[j]for j in js)
            U=ss[0][0]|ss[1][0]|ss[2][0];M=ss[0][1]&ss[1][1]&ss[2][1]
            def ed(G,side):
                return [(1<<i)|(1<<j)for i,j in combinations(range(8),2)if not(G[i]&G[j])
                        and not any(s[side]>>i&1 and s[side]>>j&1 for s in ss)]
            ae=ed(G,0);be=ed(cols,1)
            la=[(i,j)for i,j in combinations(range(8),2)if max(G[i].bit_count(),G[j].bit_count())<=1
                and all(r.bit_count()==2-(k in (i,j))for k,r in enumerate(G)if U>>k&1)
                and I.match_ok(ae,(1<<i)|(1<<j),1)]
            L=[ins for k in range(3)for ins in combinations([j for j in range(8)if M>>j&1 and cols[j].bit_count()<=1],k)
                    if I.match_ok(be,sum(1<<j for j in ins),3-k)]
            if not la or not L:continue
            assert L==[()]
            for tips in la:
                T=sum(1<<k for k in tips)
                tt=tuple(sorted((T&a).bit_count()for a,b in ss));tip_hist[tt]+=1
                assert max(tt)>0
                for a,b in ss:marks.add(signature(G,a,b,tips))
                states.append((tuple(G),ss,tips))
    assert len(states)==134 and len(marks)==75
    return marks,states
def complete(g,ps,tips):
 # R' sites all are b-negative; its 2 root mates are positions 8 and 9,
 # its last two sites need degree2. Four L' sites are exchangeable non-tips.
 Ltar=[2-(i in tips)for i in range(12)];Rtar=[2]*8+[1,1,2,2]
 rows=list(g);avail=[Rtar[j]-sum((x>>j)&1 for x in g)for j in range(12)]
 def sides(i):
  if i==8:yield from end(0,0);return
  take=Ltar[i]-g[i].bit_count()
  for vw in combinations([j for j in range(8,12)if avail[j]],take):
   m=sum(1<<j for j in vw);v=g[i]|m
   if any((r&v).bit_count()>1 for r in rows[:i]):continue
   for j in vw:avail[j]-=1
   rows[i]=v
   yield from sides(i+1)
   rows[i]=g[i]
   for j in vw:avail[j]+=1
 def end(i,lo):
  if i==4:
   if not any(avail):yield tuple(rows)
   return
  for p,q in combinations([j for j in range(12)if avail[j]],2):
   m=1<<p|1<<q
   if m<lo or any((r&m).bit_count()>1 for r in rows):continue
   avail[p]-=1;avail[q]-=1;rows.append(m)
   yield from end(i+1,m)
   rows.pop();avail[q]+=1;avail[p]+=1
 yield from sides(0)
def reverse(G,a,b):
 R=tuple(j for j in range(8)if b>>j&1)+(8,9,10,11)
 L=tuple(i for i in range(8)if a>>i&1)+(8,9,10,11)
 g=tuple(sum(((G[i]>>j)&1)<<k for k,i in enumerate(L))for j in R)
 # Inverse marks picked R: the same four B_i sites, picked L: same four A_i sites
 return g,15,15,(4,5)
def exactHost(G,charts,tL,tR=(8,9)):
 col=tuple(sum((x>>j&1)<<i for i,x in enumerate(G))for j in range(12))
 fL=[];fR=[]
 for a,b in charts:
  fL.append(a);fR.append(b)
  hL=hR=0
  for i,r in enumerate(G):
   if a>>i&1:continue
   n=(r&b).bit_count()
   if n>1:return False
   if n:hL|=1<<i
  for j,r in enumerate(col):
   if b>>j&1:continue
   n=(r&a).bit_count()
   if n>1:return False
   if n:hR|=1<<j
  if any((r&hR)for i,r in enumerate(G)if hL>>i&1):return False
  forced=[i for i in range(2)if a>>tL[i]&1 or b>>tR[i]&1]
  if any(hL>>tL[i]&1 or hR>>tR[i]&1 for i in forced):return False
  if hL.bit_count()+hR.bit_count()+len(forced)>8:return False
  fL.append(hL);fR.append(hR)
 if any(G[i]>>j&1 for i,j in zip(tL,tR)):return False
 def match(G,t,F):
  rem=4095^sum(1<<i for i in t)
  p=[]
  for i in range(12):
   u=0
   for j in range(12):
    if i!=j and not(G[i]&G[j])and not any(m>>i&1 and m>>j&1 for m in F):u|=1<<j
   p.append(u)
  def ok(m):
   if m==0:return True
   h=m&-m;i=h.bit_length()-1;q=(m^h)&p[i]
   while q:
    z=q&-q;q^=z
    if ok(m^h^z):return True
   return False
  return ok(rem)
 return match(G,tL,fL)and match(col,tR,fR)
@lru_cache(None)
def continuations(G):
 g=list(G);C=[sum(((r>>j)&1)<<i for i,r in enumerate(g))for j in range(8)]
 aa=(4,5); ar=15;br=15
 x=[]
 for ix,b in enumerate(I.MASK):
  wr=[I.PACK[ix][v]for v in g]
  for a,(i,j,k,l)in zip(I.MASK,I.AB):
   if a==ar and b==br:continue
   if not tab[wr[i]|wr[j]<<4|wr[k]<<8|wr[l]<<12] or I.cross(g,a^255,b):continue
   if any(g[t].bit_count()!=2-int(t in aa)for t in (i,j,k,l)):continue
   x.append((a,b))
 def compat(cd,ef):
  a,b=cd;c,d=ef
  u=(a&c).bit_count();v=(b&d).bit_count()
  if u>2 or v>2:return False
  if u==v==2:
   if sum((r&b&d).bit_count()for i,r in enumerate(g)if (a&c)>>i&1)!=3:return False
   if I.cross(g,a&~c,d&~b)or I.cross(g,c&~a,b&~d):return False
  return True
 xx=[cd for cd in x if compat(cd,(ar,br))]
 return [(cd,ef)for cd,ef in combinations(xx,2)if compat(cd,ef)]
def unpack(a,ids):return sum(1<<i for j,i in enumerate(ids)if a>>j&1)
def collect(comp,v):return tuple(i for i in range(12)if comp>>i&1 and i not in v)
@lru_cache(maxsize=250000)
def nexts(G,SL,SR,a,b,tL,tR):
 if not(all((SL>>i)&1 for i in tL)and all((SR>>j)&1 for j in tR)):return[]
 flip=SL.bit_count()==4
 if flip: 
  A,ac=SR,b; B,bc=4095^SL,a; ta=tR
  L=collect(B&bc,())+collect(B&~bc,())
  R=collect(A&ac,())+ta+collect(A&~ac,ta)
  g=tuple(sum(((G[i]>>j)&1)<<k for k,i in enumerate(L))for j in R)
 else:
  A,ac=SL,a;B,bc=4095^SR,b;ta=tL
  L=collect(A&ac,())+ta+collect(A&~ac,ta)
  R=collect(B&bc,())+collect(B&~bc,())
  g=tuple(sum(((G[i]>>j)&1)<<k for k,j in enumerate(R))for i in L)
 if len(R)!=8 or len(L)!=8:return []
 if signature(g,15,15,(4,5)) not in QSIGN:return []
 W=[]
 for cd,ef in continuations(g):
  cols=[]
  for c,d in (cd,ef):
   cols.append((unpack(d,L),unpack(c,R))if flip else(unpack(c,L),unpack(d,R)))
  if exactHost(G,[(a,b)]+cols,tL,tR):
   W.append(tuple(cols))
 return W
def six(x,y):return (x[0]&y[0]).bit_count()==2 and (x[1]&y[1]).bit_count()==2
def testwalk(G,sl,sr,incoming,tL,tR,past,depth,moves=(),groups=None):
 if groups is None:groups=[tuple(past)]
 moves=moves+(incoming,)
 if depth==0:return True
 a,b=incoming
 for extra in nexts(G,sl,sr,a,b,tL,tR):
  grp=(incoming,)+extra;new=past+list(extra)
  if set(grp)&set(groups[-1])!={incoming}:continue
  if len(moves)>=3:
   e,f,h=moves[-3:];good=six(e,f)and six(f,h)
   if good and any(six(x,e)and six(h,x) for x in (set(groups[-3])&set(grp))):continue
  if not exactHost(G,new,tL,tR):continue
  if depth==1:return True
  for c,d in extra:
   if testwalk(G,sl^c,sr^d,(c,d),tL,tR,new,depth-1,moves,groups+[grp]):return True
 return False

def main():
 global QSIGN
 QSIGN,states=models();H=Counter();nn=0
 for g,ps,tL in states:
  best=0;n=0
  z=[i for i,(a,b)in enumerate(ps)if not(a&sum(1<<k for k in tL))]
  for G in complete(g,ps,tL):
   if not z or all(signature(*reverse(G,*ps[i]))not in QSIGN for i in z):continue
   for tR in ((8,9),(9,8)):
    if not exactHost(G,ps,tL,tR):continue
    n+=1
    for i in z:
     a,b=ps[i]
     for d in range(best+1,5):
      if not testwalk(G,255^a,3840^b,(a,b),tL,tR,list(ps),d):break
      best=d
  H[best]+=1;nn+=n
 assert H=={0:78,1:51,2:2,3:3} and nn==2792
 print('PASS 134 three-source tip templates, 75 marked graph signatures; 2792 host/orientations; maximum lengths:',sorted(H.items()))
if __name__=='__main__':main()
