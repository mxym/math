from pathlib import Path
import json,gzip,base64,hashlib,collections,sys
def main(d):
 d=Path(d);manifest=json.loads((d/'manifest.json').read_text());cnt=collections.Counter();alltypes=collections.Counter()
 for e in manifest['edges']:
  k='tail%d'%e;v=manifest['streams'][k];data=''.join((d/('%s-%02d.b64'%(k,i))).read_text().strip()for i in range(v['parts']));raw=gzip.decompress(base64.b64decode(data,validate=True));assert hashlib.sha256(raw).hexdigest()==v['sha256']
  rec=json.loads(raw)
  for parent in rec.values():
   for typ,r in parent.get('rings',{}).values():
    alltypes[typ]+=1
    if typ=='short':
     q,n,*more=r;q=abs(q);assert (q,n)!=(2,22);cnt[q,n]+=1
 print(d.name, 'ring receipts',sum(alltypes.values()), 'short receipts',cnt.total(), sorted(cnt.items()))
if __name__=='__main__':
 for d in sys.argv[1:]:main(d)
