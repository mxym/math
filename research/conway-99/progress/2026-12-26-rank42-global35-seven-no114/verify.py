import sys,importlib.util as il,inspect,itertools as I,collections
f=il.spec_from_file_location('pr',sys.argv[1]+'/verify.py');pr=il.module_from_spec(f);f.loader.exec_module(pr)
s=inspect.getsource(pr.both).replace('for e in range(n*(27+n)//18+1):','for e in [114]:');exec(s,pr.__dict__)
Q=pr.both(35,7,0,128);qs=[(m,c,r)for e,m,c,r in Q if pr.walkcut(35,7,e,0,m,c)];print('114',len(Q),qs,flush=True)

rows=[]
for m,c,r in qs:
 for h,o,so,k in pr.cut(35,114,m,0,c):
  cnt=dict(h);even=[(d,a)for d,a in h if d%2==0];assert o==34 and even==[(2 if r==1 else 4,1)]
  assert r in (1,3) and cnt.get(1,0)<=1
  if r==3:assert sum(a for d,a in h if d<=3)<4
  rows.append((m,r,h))
assert len(qs)==19 and len(rows)==9 and len([1 for m,r,h in rows if r==1])==5
print('PASS all nine physical degree histograms fail their marked-one/three-edge board')
