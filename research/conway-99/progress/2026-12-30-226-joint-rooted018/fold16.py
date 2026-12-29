from pathlib import Path
import json
from collections import defaultdict,Counter
from rowgen import pairs,ix
exec(Path('canon16.py').read_text().split('def run():')[0].replace("return (tuple(color[i]for i in pi),bytes(A[i][j]for jj,j in enumerate(pi)for i in pi[:jj])),1","return (tuple(color[i]for i in pi),bytes(A[i][j]for jj,j in enumerate(pi)for i in pi[:jj])),[pi]").replace("b,a=visit(pp)","b,a=visit(pp)").replace("elif b==best:mult+=a","elif b==best:mult+=a"))
def bits(x):
 while x:
  u=x&-x;yield u.bit_length()-1;x^=u
def tr(mask,perm):return sum(1<<perm[i]for i in bits(mask))
def other(name='can16-ids.json'):
 sr=json.loads(Path('k2-16.json').read_text()); sd=json.loads(Path(name).read_text()); grouped=defaultdict(set)
 for i,n,raw,ii in sd:
  if n<2:continue
  b,c,t,P,N,m=sr[i];P,N,b,c=map(int,(P,N,b,c))
  a,perms=canon(P,N)
  for pi in perms:
   gpi=[pi.index(j)for j in range(14)]
   # canonical stored relation pi relabels old mate to new index involution, not necessarily j^1!
   # re-normalise by numbering cells according to earliest canonical label, internal order by canonical label
   co=[tuple(sorted((gpi[u],gpi[u^1])))for u in range(0,14,2)];co.sort();flat=sum((list(j)for j in co),[]);gpi=[flat.index(j)for j in gpi]
   g=[0]+[j+1 for j in gpi]+[ix[tuple(sorted((gpi[u],gpi[v])))]for u,v in pairs]; grouped[a].add((gpi[0],gpi[2],gpi[t],tr(b,g),tr(c,g),tr(P,g),tr(N,g)))
 return grouped
# discard erroneous premature lookup of canonical arbitrary labelling
def cmp(u,v):
 posu,bu=u;posv,bv=v
 if posu==posv and bu==bv:return None
 S=(posu^posv).bit_count()+(bu^bv).bit_count()+2*((posu&bv)|(posv&bu)).bit_count()
 # diff computed from |p-p'| + |b-b'| plus 2 if positive in opposite negative
 if not S%2==0:raise ValueError(S)
 if S<14 or S in [16,24,26]:return 'norm'+str(S)
 if posu==posv and S<28:return 'same'+str(S)
 A=(posu&~posv)|(bv&~bu); B=(posv&~posu)|(bu&~bv)
 if S<=22:
  if (posu&bv)|(posv&bu):return 'double'
  for T in (A,B):
   if any(j<15 and ad[j]&T for j in bits(T)):return 'edge'
  if S==14:
   if any(((ad[j]&A).bit_count()>1 or (ad[j]&B).bit_count()>1) for j in range(15)if not (((A|B)>>j)&1)):return 'Fano'
   for j in bits(posu&posv):
    if ((A|B)&ad[j])==0:return 'Fblind'
  if S in [18,20] and posu!=posv:
   for j in bits(posu&posv):
    if ((A|B)&ad[j])==0:return 'Bblind'+str(S)
 return None
ad=[sum(1<<j for j in range(1,15))]+[1|(1<<(1+(i^1)))|sum(1<<v for e,v in ix.items()if i in e)for i in range(14)]
if __name__=='__main__':
 gs=other();hist=Counter();cross=Counter();surv=[];rhist=Counter()
 for idx,(a,rows)in enumerate(gs.items()):
  assert len(set((P,N)for p,q,t,b,c,P,N in rows))==1
  assert len(set(x[:3]for x in rows))==2
  ff=[]
  for y,w in combinations(sorted(rows),2):
   if y[:3]==w[:3]:continue
   def fields(y):
    p,q,t,b,c,P,N=y;return [((1<<(p+1))|(1<<(q+1)),b), ((1<<(p+1))|(1<<(t+1)),c)]
   bad=next((k for b1 in fields(y)for b2 in fields(w)if(k:=cmp(b1,b2))),None)
   cross[bad]+=1
   if bad is None:ff.append((y,w))
  hist[bool(ff)]+=1
  if ff:surv.append((idx,ff));rhist[(ff[0][0][:3],ff[0][1][:3])]+=1
 print('shapes',len(gs),'hist',hist,'pairs',cross,'surv',sum(len(r)for _,r in surv),flush=True);Path('can16-surv.json').write_text(json.dumps(surv,separators=(',',':')))
