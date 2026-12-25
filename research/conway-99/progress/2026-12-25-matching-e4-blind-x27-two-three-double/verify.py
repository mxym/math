"""Rebuild all graph supports; check each strict integer certificate."""
import base64,lzma,json
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from rebuild import rebuild
ROOT=Path(__file__).resolve().parent
def read():
 raw=''.join(p.read_text().strip()for p in sorted(ROOT.glob('prices.*.b64')))
 return json.loads(lzma.decompress(base64.b64decode(raw,validate=True)))
def stream(B,D):
 assert len(D)==len(B)==4869
 def put(p):
    assert isinstance(p,list)and p and all(len(v)==2 and all(type(i)is int for i in v)for v in p)
    return str(len(p))+' '+' '.join(str(i)for v in p for i in v)
 ans=[str(len(B))];t=0
 for b,rec in zip(B,D):
    ans.append(' '.join(map(str,b)));typ,doc=rec
    if typ=='P':ans.append('P '+put(doc));continue
    assert typ=='T';t+=1;dd,pp=doc;ans.append('T '+str(len(dd)))
    for group in dd:
        ans.append(str(len(group)))
        for m,v,q in group:ans.append(str(m)+' '+str(v)+' '+('N'if q=='N'else 'P '+put(q)))
    ans.append(put(pp))
 assert t==4
 return '\n'.join(ans)+'\n'
def run_t(B):
 with TemporaryDirectory()as w:
    exe=str(Path(w)/'integer-replay')
    run(['c++','-std=c++17','-O2',str(ROOT/'columns.cpp'),'-o',exe],check=True)
    run([exe],input=stream(B,read()),text=True,check=True)
if __name__=='__main__':
 b,c=rebuild();print('Exact census:',dict(c),len(b),'PSD supports.',flush=True);run_t(b)
