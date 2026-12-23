"""Usage: python extension.py binding.py old307.json extra25.json verify.py
Inputs other than extra25.json are the public 240382d receipt packet files."""
from pathlib import Path
import sys,json,collections as co
binding,old,extra,kernel=sys.argv[1:];ns={'__name__':'__main__'}
sys.argv=[binding,old];exec(compile(Path(binding).read_text(),binding,'exec'),ns)
rows=ns['allrecords'];oldset=set(json.loads(Path(old).read_text()));cert=json.loads(Path(extra).read_text())
prior={o for n,b,k,d,o in rows if k==-4 and f'{n}/{b}' in oldset};by=co.defaultdict(list)
for n,b,k,d,o in rows:
 if k<0:
  assert k==-4
  by[o].append((n,b))
assert len(by)==332 and sum(map(len,by.values()))==472 and len(prior)==307
remaining={f'{n}/{b}' for n,b in (min(v)for o,v in by.items()if o not in prior)}
assert len(remaining)==25 and remaining==set(cert)
print('FULL CATALOG: 472 labels across 332 orbits; 25 extra receipt keys exactly bound')
s=Path(kernel).read_text()
s0='assert len(ALL)==307 and 0<=shard<count';assert s.count(s0)==1
s=s.replace(s0,'assert len(ALL)==25 and 0<=shard<count');sys.argv=[kernel,extra];exec(compile(s,kernel,'exec'),{'__name__':'__main__'})
