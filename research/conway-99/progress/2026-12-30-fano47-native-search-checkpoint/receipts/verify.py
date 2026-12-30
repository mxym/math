from pathlib import Path
import base64,gzip,hashlib,json,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def run():
 seen=set()
 for F in sorted(P.glob('interval*.b64')):
  a,b=map(int,F.stem.removeprefix('interval-').split('-'))
  records=json.loads(gzip.decompress(base64.b64decode(F.read_text().strip(),validate=True)))
  assert [(r['start'],r['stop'])for r,s,t in records]==[(x,min(x+100,b))for x in range(a,b,100)]
  for r,rows,log in records:
   s=rows.encode();t=log.encode();assert sha(s)==r['sha']and sha(t)==r['details']and r['src']=='7407aa38b4d9f4332c72478d0a73714b8ca7cc0d2e80b3c0f463812c462c91ed'
   ll=[tuple(map(int,x.split()))for x in rows.splitlines()];keys={(x[0],x[4])for x in ll};assert len(keys)==len(ll)==r['rows'] and r['reached']==sum(x[7]for x in ll)==0
   assert {x[0]for x in ll}==set(range(r['start'],r['stop']))and {(x[0],m)for x in ll for m in ((0,4) if x[2:4]==(36,-1)else (0,))}==keys
   assert all(x[2]in(36,37)and x[3]in(-1,1)for x in ll)
  assert not (set(range(a,b))&seen);seen.update(range(a,b));print('PASS recorded interval',a,b,len(records))
 assert seen==set(range(len(seen)));print('PASS contiguous distinct completed marks',len(seen),'no inference about the remaining marks')
if __name__=='__main__':run()
