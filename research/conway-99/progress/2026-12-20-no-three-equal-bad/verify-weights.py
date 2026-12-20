"""Optional independent terminal Farkas proof for no-three-equal-bad.
Run: python3 verify-weights.py no-three-equal-bad.py weights.json
Regenerates all 15,051 charts and all edge-incidence blocks. No LP solver is used.
"""
import json,sys,importlib.util
spec=importlib.util.spec_from_file_location("marked_census",sys.argv[1])
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
with open(sys.argv[2]) as f:weights=json.load(f)
seen=set();verts=0;lrows=0
for o,st in M.coreclasses():
 cache={}
 for j,(ids,mates,posts) in enumerate(M.triples(o)):
  dd=M.data(ids,mates,posts)
  if dd is None:continue
  key=tuple(dd[2].values())
  if key not in cache:cache[key]=M.bsolve(dd,False) or []
  if not cache[key]:continue
  D=M.fullwords(dd)
  if D is None:continue
  for ib,b in enumerate(cache[key]):
   verts+=1;profile=M.aprofiles(D,b)
   if not profile:continue
   A,rhs=profile;k=f'{o}:{j}:{ib}'
   w=dict(weights[k]);seen.add(k)
   assert len(w)==len(weights[k]) and all(isinstance(t,int)and isinstance(q,int)and 0<=t<len(rhs)+12 for t,q in w.items())
   # Target is (all P-pair and P-to-cell-group demands, 12 mandatory profile choices).
   target=sum(w.get(t,0)*int(h)for t,h in enumerate(rhs))+sum(w.get(len(rhs)+i,0)for i in range(12))
   assert target>0
   # Each legal option supplies its incidence score and exactly one row choice.
   for i,opts in enumerate(A):
    for terms,unused1,unused2 in opts:
     lrows+=1
     assert w.get(len(rhs)+i,0)+sum(w.get(t,0)*h for t,h in terms)<=0
assert seen==set(weights) and len(seen)==224 and verts==344
print('certified',len(seen),'positive targets;',lrows,'nonpositive profile columns; B decompositions',verts)
