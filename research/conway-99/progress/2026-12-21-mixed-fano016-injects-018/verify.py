import gzip,json,hashlib
from pathlib import Path
from collections import Counter
from overlay import templates as library,GG,inverses,fullcanon,canonsem,combine
from quotas import make
def key(Z):return hashlib.sha256(','.join(map(str,Z)).encode()).hexdigest()
def main():
 certs=json.loads(gzip.decompress(Path(__file__).with_name('certificates.json.gz').read_bytes()))
 panes=library();assert len(panes)==22 and sum(map(len,panes.values()))==172
 count=Counter();sources=set()
 for Z in GG:
  ss=set()
  for a,c in inverses(Z):
   info=fullcanon(Z,a,c)
   if info is None:continue
   K,vs=info
   for v in vs:
    for s in panes[K]:
     nm=canonsem([sum(((w>>j)&1)<<k for j,k in enumerate(v))for w in s]);ss.add((a,c,nm))
  count['second signatures']+=len(ss)
  for a,c,v in sorted(ss):
   for D in combine(Z,a,c,v):
    count['cores']+=1;b,cells=make(D)
    if cells is None:count[b[0]]+=1;continue
    code=key(D);assert code in certs;sources.add(code)
    w=[0]*len(b)
    for i,d in certs[code]:
     assert w[i]==0 and type(d)==int;w[i]=d
    assert sum(x*t for x,t in zip(w,b))<0
    assert all(sum(w[i] for i in col)>=0 for col in cells)
    count['integer Farkas']+=1
 assert set(certs)==sources and count['cores']==192 and count['second signatures']==2368 and count['integer Farkas']==44
 print('canonical split frames 22, six-site patterns 172');print(dict(count));print('PASS: every oriented 018 supports at most one rooted mixed 014/016 triple incidence.')
if __name__=='__main__':main()
