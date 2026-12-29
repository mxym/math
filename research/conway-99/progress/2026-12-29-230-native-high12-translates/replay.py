from pathlib import Path
import argparse,base64,gzip,json,runpy
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=here.parent/'2026-12-29-230-native-high12-clusters');a=p.parse_args()
B=runpy.run_path(str(a.base/'verify.py'));Q=runpy.run_path(str(here/'verify.py'))['check'];gene=runpy.run_path(str(here/'receipt.py'))['getcheck']
docs=json.loads(gzip.decompress(base64.b64decode((here/'proofs.b64').read_bytes(),validate=True)));bank={};tt=[0]*3;gg=[];rr=0
assert [tuple(d['case'])for d in docs]==[(1,1),(1,7),(1,8),(3,20)]
for doc in docs:
 j,k=doc['case'];n=list(map(int,B['pops'][j-1]))
 if j not in bank:bank[j]=B['census'](n)[-1]
 word=bank[j][k];ok,seen=gene(B,n,word,doc['receipts'])
 c,e,s,g,m=Q(n,word,doc['dual'],doc['rays'],B,ok)
 assert g>0 and m>=0 and seen==set(doc['receipts'])
 for i,v in enumerate((c,e,s)):tt[i]+=v
 gg.append(g);rr+=len(seen);print(j,k,c,e,s,g,sorted(seen),flush=True)
print('PASS',tt,'minimum gap',min(gg),'negative columns independently excluded by a literal integral shift',rr)
