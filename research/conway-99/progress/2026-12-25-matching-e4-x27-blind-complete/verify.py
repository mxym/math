"""Rebuild the entire finite signed domain and verify all integer separating prices."""
import base64,lzma
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from rebuild import rebuild
ROOT=Path(__file__).resolve().parent
MODE='blind'
def replay(B):
 data=b''.join(p.read_bytes().strip()for p in sorted(ROOT.glob('prices.*.b64')))
 buf=iter(lzma.decompress(base64.b64decode(data,validate=True)))
 def num():
    a=s=0
    while True:
        x=next(buf);a|=(x&127)<<s
        if x<128:return a
        s+=7;assert s<63
 def price():
    n=num();assert 0<n<=466
    s=[str(n)];i=-1
    for _ in range(n):
        d=num();assert d>0;i+=d;v=num();a=-(v//2+1)if v&1 else v//2
        assert a;s.extend([str(i),str(a)])
    return ' '.join(s)
 def layer(out):
    k=num()
    if not k:print('P',price(),file=out);return
    print('T',k,file=out)
    for _ in range(k):
        m=num();print(m,file=out)
        for _ in range(m):
            mask=num();near=num();flag=num();assert flag in (0,1)
            print(mask,near,'N'if flag==0 else 'P '+price(),file=out)
    print(price(),file=out)
 assert num()==len(B)
 with TemporaryDirectory()as w:
    ex=str(Path(w)/'audit');run(['c++','-std=c++17','-O2',str(ROOT/'columns.cpp'),'-o',ex],check=True)
    with (Path(w)/'stream').open('w+')as f:
      print(len(B),file=f)
      for b in B:
        print(*b,file=f)
        if MODE=='blind':layer(f);continue
        k=num()
        if not k:print('P',price(),file=f);continue
        print('T',k,file=f)
        for _ in range(k):
            print(num(),file=f);layer(f)
      assert next(buf,None)is None;f.seek(0);run([ex],stdin=f,check=True)
if __name__=='__main__':
 b,c=rebuild();print('Full exact census:',dict(c),len(b),'PSD supports.',flush=True);replay(b)
