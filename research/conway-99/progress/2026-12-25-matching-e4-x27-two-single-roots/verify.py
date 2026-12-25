import base64,lzma,json
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from rebuild import rebuild
ROOT=Path(__file__).resolve().parent
def check(B):
 raw=''.join(x.read_text().strip()for x in sorted(ROOT.glob('prices.*.b64')))
 data=json.loads(lzma.decompress(base64.b64decode(raw,validate=True)))
 assert len(B)==len(data)==855
 def put(p):
    assert p and all(len(r)==2 and all(type(i)is int for i in r)for r in p)
    return str(len(p))+' '+' '.join(str(i)for r in p for i in r)
 rows=[str(len(B))]
 for q,(c,d)in zip(B,data):
    rows.append(' '.join(map(str,q)))
    if c=='P':rows.append('P '+put(d));continue
    assert c=='T';rows.append('T '+str(len(d)))
    rows.extend(str(k)+' '+put(p)for k,p in d)
 with TemporaryDirectory()as w:
    exe=str(Path(w)/'integer-columns');run(['c++','-std=c++17','-O2',str(ROOT/'columns.cpp'),'-o',exe],check=True)
    run([exe],input='\n'.join(rows)+'\n',text=True,check=True)
if __name__=='__main__':
 B,ct=rebuild();print('Exact census:',dict(ct),len(B),'positive-semidefinite supports.',flush=True);check(B)
