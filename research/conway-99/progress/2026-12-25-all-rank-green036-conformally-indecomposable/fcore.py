from pathlib import Path
from itertools import combinations, permutations
from collections import Counter
import json,itertools,sys
src=(Path(__file__).parent/'screens.py').read_text();exec(src[:src.index('S=Counter()')]);S=Counter()
def build(ii,xp,xn):
 idx,bag=full[ii];P,Q,*gg=charts[idx];mc=gg[:16];ext=[0]*11+list(bag);col=[*mc,*[(p&Q).bit_count()-(p&P).bit_count()for p in ext]]
 x=[0]*99
 for sg,k in [(1,xp),(-1,xn)]:
  ix=[i for i,v in enumerate(mc)if v==sg]+sorted([i for i in range(16,99)if col[i]==sg],key=lambda i:ext[i-16]);assert len(ix)==18
  for j,i in enumerate(ix):
   if k>>j&1:x[i]=sg
 H=[i for sg in (1,-1)for i in range(99)if x[i]==sg];U=list(range(16))+sorted(i for i in H if i>=16)
 assert len(U)==26 and len(H)==14
 return ext,col,x,H,U,P,Q
full=json.load(open('full.json'));cases=json.load(open('lives7.json'))
from functools import lru_cache
@lru_cache(maxsize=1)
def all_fano():
 pairs=set(combinations(range(7),2));result=set()
 def rec(available,lines):
  if not available:
   assert len(lines)==7;result.add(tuple(sorted(lines)));return
  i,j=min(available)
  for k in range(7):
   triple=sorted((i,j,k))
   if len(set(triple))!=3:continue
   uses=set(combinations(triple,2))
   if uses<=available:rec(available-uses,lines+[sum(1<<x for x in triple)])
 rec(pairs,[]);return result
def possible(x,H,U,ext):
 # Generate all 30 systems of lines on the seven fixed positive points.
 lines=[{(k+i)%7 for k in (0,1,3)}for i in range(7)]
 bases=sorted({tuple(sorted(sum(1<<p[i]for i in line)for line in lines))for p in permutations(range(7))})
 assert len(bases)==30 and set(bases)==all_fano()
 lookup=lambda i,j:(A[i]>>j&1)if j<16 else(ext[j-16]>>i&1)
 # Positive neighbors of a negative point are the complements of the triples.
 out=[]
 for lines in bases:
  avail=[]
  for j in H[7:]:
   opt=[]
   for li,m in enumerate(lines):
    if all((lookup(min(i,j),max(i,j))==1-(m>>t&1)) for t,i in enumerate(H[:7]) if min(i,j)<16):opt.append(li)
   avail.append(opt)
  if not all(avail):continue
  def rec(k,bs,used):
   if k<7:
    for li in avail[k]:
     if not(used>>li&1):rec(k+1,bs+[li],used|(1<<li))
   else:
    rows=[A[i]|sum(1<<j for j,v in enumerate(U[16:],16)if ext[v-16]>>i&1)for i in range(16)]+[ext[v-16]for v in U[16:]]
    for j,t in enumerate(bs):
     m=lines[t];v=U.index(H[7+j])
     for i,q in enumerate(H[:7]):
      if not(m>>i&1):
       u=U.index(q);rows[u]|=1<<v;rows[v]|=1<<u
    if all((rows[i]&rows[j]).bit_count()<=2-(rows[i]>>j&1)for i,j in combinations(range(26),2)):out.append(rows)
  rec(0,[],0)
 return out
if __name__=='__main__':
 pat=Counter();out=[]
 for t,(ii,xp,xn)in enumerate(cases):
  ext,g,x,H,U,P,Q=build(ii,xp,xn);rs=possible(x,H,U,ext);out+= [(t,r)for r in rs];pat[len(rs)]+=1
  if t%20==19:print(t,pat,len(out),flush=True)
 print('all',pat,len(out));open('cores7.json','w').write(json.dumps(out,separators=(',',':')))
