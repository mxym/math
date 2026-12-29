import gzip,base64,hashlib,collections,tempfile,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checkrows import steps,readboard,verify
def run():
 p=Path(__file__).resolve().parent
 manifest=[('hard',280,946),('cross',43,165)]
 keys=collections.Counter()
 with tempfile.TemporaryDirectory() as tmp:
  for tag,n,imp in manifest:
   f,t=[Path(tmp)/x for x in ['boards','trace']]
   for u,v in [(tag+'.boards.gz',f),(tag+'.trace.gz',t)]:v.write_bytes(gzip.decompress(base64.b64decode(b"".join(z.read_bytes() for z in sorted(p.glob(u+".*.b64"))),validate=True)))
   seen=set();cnt=tot=0
   for a,b in zip(readboard(f),steps(t),strict=True):
    name,L,H,F=a; z=name.split();key=tuple(map(int,z[2:7]));id=tuple(map(int,z[2:]))
    assert id not in seen;seen.add(id);keys[key]+=1
    assert len(F)==8 and [q for P,N,q in F]==[2]*4+[1]*4
    assert all(P&N==0 and (P.bit_count(),N.bit_count())==((2,24)if q==2 else(5,16)) for P,N,q in F)
    for i in range(99):
     assert L[i]&~H[i]==0 and not(H[i]>>i&1)
     for j in range(i):
      assert (L[i]>>j&1)==(L[j]>>i&1) and (H[i]>>j&1)==(H[j]>>i&1)
    verify(a,b);cnt+=1;tot+=len(b)
   assert(cnt,tot)==(n,imp);print('PASS',tag,cnt,'labelled boards;',tot,'independent integer row implications')
 assert sorted(keys.values())==[33,43,247]
 print('PASS three explicit physical keys; total 323. No assertion about other domain keys.')
if __name__=='__main__':run()
