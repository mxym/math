"""Exact 311 catalog and far replay using the previously released 312 core and only NumPy."""
import sys,runpy,json,hashlib,time,base64,lzma,multiprocessing as mp
from collections import Counter
base=runpy.run_path(sys.argv[1]);REPS=[]
def chunkcheck(t):
 from collections import Counter
 j0,j1=t;H=Counter();bad=[]
 for j in range(j0,j1):
  r,u,v,geom,pos,stock=base['test_anchor_ix']((3,1,1),REPS[j]);H[r]+=1
  if u is None or stock!=0:bad.append((j,r,u,v,geom,pos,stock))
 return j0,dict(H),bad
if __name__=='__main__':
 start=time.monotonic();ix=(3,1,1)
 if '--literal' not in sys.argv:
  S=base['join'](ix);REPS,full,group=base['orbit_subset'](base['getgs'](ix),S)
  assert (len(S),len(REPS),full,group)==(157748,78889,630992,8)
 else:
  enc=''.join(open(sys.argv[sys.argv.index('--literal')+1],encoding='ascii').read().split())
  raw=lzma.decompress(base64.b85decode(enc)); assert len(raw)==3155560
  REPS=tuple(tuple(tuple(int.from_bytes(raw[j+20*sd+5*k:j+20*sd+5*k+5],'little') for k in range(4)) for sd in range(2)) for j in range(0,len(raw),40))
 raw=b''.join(int(x).to_bytes(5,'little') for row in REPS for sd in row for x in sd)
 assert hashlib.sha256(raw).hexdigest()=='b6978558e3058cd072f87b1da23b0a123b561bc1f06a6451a4d2cf32e8adb6f6'
 assert hashlib.sha256(json.dumps(sorted(REPS),separators=(',',':')).encode()).hexdigest()=='0cc2f205725e422009ab97a1a29cf10273228f407ff9f6ab440217ac8a79c6c3'
 print('311 bound material',len(REPS),'elapsed',round(time.monotonic()-start,2),flush=True)
 spans=[(i,min(i+200,len(REPS))) for i in range(0,len(REPS),200)]
 n=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 1
 pool=mp.get_context('fork').Pool(n) if n>1 else None
 work=pool.imap_unordered(chunkcheck,spans) if pool else map(chunkcheck,spans)
 H=Counter();lost=[];count=0
 for j,values,fail in work:
  H.update(values);lost+=fail;count+=sum(values.values())
  if count%5000==0:print('311 witness',count,dict(H),len(lost),flush=True)
 if pool:pool.close();pool.join()
 print('311 complete',count,sorted(H.items()),'open',lost,'seconds',round(time.monotonic()-start,2),flush=True)
 assert count==78889 and not lost

 assert H=={38:14,39:551,40:78324}
