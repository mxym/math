"""Independent row-by-row phase-free checks on the exported candidate profiles."""
from check import *
def control(L):
 pts,edges,o,R=getrows(L)
 rows=json.loads(Path(str(L)+'.json').read_text())
 b,h=profile(L)
 hist=Counter()
 allzero=0
 for idx,word,tag,B,D,fail,dpass in rows:
  vals={v:0 for v in F}
  vals.update(zip(pts,map(int,word)))
  if tag=='reject':continue
  for j in B+dpass:
   p=pts[j]
   for q in F:
    if p==q:continue
    ray=(p,q,norm(add(p,q)),norm(add(p,q,-1)))
    c=(sum(h[v]for v in ray)-45)//3
    assert (c+8-sum(vals[v]for v in ray))%3==0
   allzero+=1
  hist[(tag,tuple(word[:66].count(t)for t in '012'),tuple(word[66:].count(t)for t in '012'))]+=1
 print('TYPES',L,sorted(hist.items()))
 print('ZERO',allzero)
 assert sum(hist.values())==143
if __name__=='__main__':
 for L in orbits():control(L)
 print('PASS')
