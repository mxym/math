from pathlib import Path
import re
P=Path(__file__).resolve().parent
anchors={};ps=outs=0
for lo,hi in [(0,1),(1,31),(31,61),(61,89)]:
 txt=(P/f'chart610-{lo}-{hi}.log').read_text(); total=[0]*4; ids=set()
 for row in txt.splitlines():
  if not row.startswith('ANCHOR '):continue
  y=list(map(int,re.fullmatch(r'ANCHOR (\d+) id=(\d+) posgraph=(\d+) entered=(\d+) fullpair=(\d+) physical=(\d+)',row).groups()));i,id,*counts=y;assert i not in anchors and i not in ids;ids.add(i);anchors[i]=id;total=[a+b for a,b in zip(total,counts)]
 assert ids==set(range(lo,hi)) and total[2:]==[0,0]
 sig=list(map(int,re.fullmatch(r'TYPED options 775 anchors 89 nodes ([\d ]+) post (\d+) terminal (\d+) (\d+)',txt.splitlines()[-1]).groups()[1:]))
 assert sig==total[1:];ps+=total[0];outs+=total[1]
assert set(anchors)==set(range(89)) and len(set(anchors.values()))==89 and (ps,outs)==(269470,205566)
print('checked disjoint 89/89 anchor ranges, 269470 seven-positive labelled diagrams; 205566 opposite searches; 0 full fourteen-site assignments')
