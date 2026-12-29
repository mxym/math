from pathlib import Path
import argparse,base64,gzip,json,runpy
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=here.parent/'2026-12-29-230-native-high12-clusters');p.add_argument('--previous',type=Path,default=here.parent/'2026-12-29-230-native-high12-translates');p.add_argument('--receipts',type=Path,default=here.parent/'2026-12-29-230-native-high12-fourth');a=p.parse_args()
B=runpy.run_path(str(a.base/'verify.py'));Q=runpy.run_path(str(a.previous/'verify.py'))['check'];gene=runpy.run_path(str(a.receipts/'receipt.py'))['getcheck']
docs=json.loads(gzip.decompress(base64.b64decode((here/'proofs.b64').read_bytes(),validate=True)));bank={};tt=[0]*3;gg=[];rr=0
assert [tuple(d['case'])for d in docs]==[(1, 4), (1, 13), (1, 73), (2, 61), (2, 81)]
assert all(d['receipts']=={} for d in docs)
# Audit old/new index overlap against the actual published price tables, not prose.
members={tuple(map(int,k.split('-'))) for k in json.loads(gzip.decompress(base64.b64decode(b''.join(x.read_bytes() for x in sorted(a.base.glob('prices-*.b64'))),validate=True)))}
assert len(members)==99 and (1,12) in members
assert a.base.name.endswith('clusters')
prefix=a.base.name[:-len('clusters')]
def add_batch(records, expected_size):
 cohort={tuple(d['case']) for d in records}
 assert len(records)==len(cohort)==expected_size and not(cohort & members)
 members.update(cohort)
add_batch([{'case':v} for v in [(1,0),(1,3),(2,0)]],3)
for name,size in [('first-quotient',10),('second-quotient',9),('translates',4),('fourth',14),('fifth',6)]:
 path=a.base.parent/(prefix+name)/'proofs.b64'
 raw=json.loads(gzip.decompress(base64.b64decode(path.read_bytes(),validate=True)))
 rec=raw if isinstance(raw,list) else [d for rows in raw.values() for d in rows]
 add_batch(rec,size)
add_batch(docs,5)
remaining=[len({(j,k)for k in range(w)}-members)for j,w in enumerate((74,83,30),1)]
assert len(members)==150 and remaining==[23,11,3]
print('HISTORY 99+3+10+9+4+14+6+5 = 150 distinct verified chart IDs; 1:12 already in first 99. Remaining',remaining,flush=True)
for doc in docs:
 j,k=doc['case'];n=list(map(int,B['pops'][j-1]))
 if j not in bank:bank[j]=B['census'](n)[-1]
 word=bank[j][k];ok,seen=gene(B,n,word,doc['receipts'])
 c,e,s,g,m=Q(n,word,doc['dual'],doc['rays'],B,ok)
 assert g>0 and m>=0 and seen==set(doc['receipts'])
 for i,v in enumerate((c,e,s)):tt[i]+=v
 gg.append(g);rr+=len(seen);print(j,k,c,e,s,g,sorted(seen),flush=True)
print('PASS',tt,'minimum gap',min(gg),'negative columns independently excluded by a literal integral shift; 37 remaining (23/11/3)',rr)
