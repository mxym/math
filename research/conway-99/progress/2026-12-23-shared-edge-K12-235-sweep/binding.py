import sys,json,collections,runpy
from pathlib import Path
D=json.loads((Path(__file__).with_name('coverage.json')).read_text());prev={tuple(x)for x in D['prev']};assert len(prev)==338
# Allow full coverage replay against the source catalogue and all four original K12 price datasets.
if len(sys.argv)>1:
 full=runpy.run_path(sys.argv[1])['allrecords'];assert len(full)==24797
 src=sum((json.loads(Path(f).read_text())for f in sys.argv[2:]),[])
 assert len(src)==3292 and len({(a,b)for a,b,k,j in src})==3292
 assert {(a,b) for a,b,k,j in src if k=='feas'}==prev
 rr=collections.defaultdict(list)
 for a,b,kk,dead,orb in full:
  if (a,b) in prev:
   assert kk==12
   rr[str(orb)].append([a,b])
 assert len(rr)==251 and all(sorted(v)==sorted((D['groups'].get(k)or D['old'][k][1]))for k,v in rr.items())
old17={(69,5),(71,5),(72,5),(531,4),(546,2),(561,9),(565,7),(569,2),(573,2),(573,38),(613,2),(621,2),(648,7),(651,7),(663,1),(568,2),(614,2)}
old=set()
for o,(tag,v,rec) in D['old'].items():
 v=set(map(tuple,v)); assert not old&v;old|=v
 if tag=='17boards':assert old17&v
 else:assert v=={(289,2)}
assert len(old)==25 and old17<=old
seen=set(old);false=set();rr=collections.Counter()
assert len(D['groups'])==235
for o,ls in D['groups'].items():
 s=set(map(tuple,ls));assert not seen&s;seen|=s
 key='/'.join(map(str,ls[0]));tag=D['results'][key];rr[tag]+=1
 if tag!='HOLD':false|=s
assert seen==prev and rr=={'HOLD':174,'HALF_EXACT':57,'HALF_EMPTY':3,'HALF_INTERVAL':1}
assert len(false)==79 and len(prev-old-false)==234
assert set(D['prices'])=={k for k,v in D['results'].items()if v=='HALF_EXACT'}
print('PASS K12-338: 25 old / 235 domains=313 labels tested / 61 new domains=79 labels rejected / 174 domains=234 labels unresolved')