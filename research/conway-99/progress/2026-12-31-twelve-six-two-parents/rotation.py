"""This identifies labelled population tables; it is not a nonexistence test."""
from pathlib import Path
import importlib.util,sys
def verify(pole):
  spec=importlib.util.spec_from_file_location('archived_pole_source',Path(pole)/'verify.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
  group=[tuple((a+d*j)%4 for j in range(4)) for a in range(4) for d in (1,-1)]
  def table(d,p):return tuple(sorted((tuple(a[j] for j in (*p,*(4+r for r in p))),n) for a,n in d.items()))
  ids=(2555,2675,2677,2687,2693,2938,2951,2953,2957,2959,2978)
  rows=list(v.gen(6));assert len(rows)==5648;full={i:v.board(*rows[i])for i in ids};assert all(sum(c.values())==99 for c in full.values())
  cs={}
  for i in ids:cs.setdefault(min(table(full[i],p)for p in group),[]).append(i)
  merged=sorted(x for x in cs.values()if len(x)>1)
  assert merged==[[2953,2957]] and table(full[2953],(1,0,3,2))==table(full[2957],(0,1,2,3))
  print('Dihedral action on the simultaneous four-corner/four-mother 99-site tables:',len(ids),'indices;',len(cs),'classes; unique nontrivial orbit',merged[0])
if __name__=='__main__':verify(sys.argv[1])
