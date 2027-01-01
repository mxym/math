"""Rebuild the c=1 singleton-cap domain from the independent three-shore atlas."""
from pathlib import Path
import sys,os,argparse,hashlib,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
p=argparse.ArgumentParser()
H=Path(__file__).resolve().parent
p.add_argument('--orbit',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps')
p.add_argument('--jobs',type=int,default=2);args=p.parse_args()
O=args.orbit.resolve()
sha=lambda b:hashlib.sha256(b).hexdigest()
def call(c,data=b''):
    return subprocess.run(list(map(str,c)),input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
def run():
    hashes={'orbits.py':'df854aa7f2992f40e43bb0991ea3452ac1e212e15ad7200a81153e42de049c30',
    'general.cpp':'cb559bff62025b7cc61b82329126292fc9adb3b5184caee9cfbe1ca3535e1ffd',
    'frames.py':'739d0d2e7308170043180cfb709b3395a7c7e343d5637832213678084930bf6e',
    'gframes.py':'88b0636fe295c7a535a179052ad22ce36262cf75e5ca9fb82725478c056bd493'}
    for f,h in hashes.items():assert sha((O/f).read_bytes())==h,(f,h)
    call([sys.executable,'-IB',O/'orbits.py'])
    for d,a in [(O,'general'),(H,'capL31'),(H,'capLstar'),(H,'capLdual')]:
        call(['g++','-O3','-std=c++17',d/(a+'.cpp'),'-o',a])
    Path('g1.rows').write_bytes(call(['./general','0','330','1']).stdout)
    sys.path.insert(0,str(O));from gframes import canon,graph,np
    frames=canon(1);assert len(frames)==5642
    cores=(''.join(' '.join(map(str,[i]+(graph(f)@(1<<np.arange(28))).tolist()))+'\n' for i,f in enumerate(frames))).encode()
    assert sha(cores)=='2115692ac407671cf6c8fd8b77a48be45205342fd57662d6919af33118a0e15c'
    p=call(['./capL31','0','5642','emit'],cores);rows=p.stdout
    assert list(map(int,p.stderr.decode().split()))==[5642,67704,1760304,147760,10778,10668]
    print('30-site stages:',p.stderr.decode().strip(),flush=True)
    assert len(rows.splitlines())==10668 and sha(rows)=='f5db0777b308b43aae27352bef448a2054cd2ba36f3493577b22fe5d3106b930'
    # Use the high root-star guard from the original front only when reproducing
    # the pinned stream. A guard in this preliminary step returns keep, never reject.
    p=call(['./capLstar','200000','1','emit'],rows);rows=p.stdout
    print('private negative stars:',p.stderr.decode().splitlines()[-1],flush=True)
    assert len(rows.splitlines())==6404 and sha(rows)=='ccc3c3f4a52847e567350009458152c4988a516dbf593addb0624dd9ee6e349d'
    row=rows.splitlines(keepends=True);ids=list(range(0,len(row),32))
    def shard(k):
        block=row[k:k+32];q=call(['./capLdual','600000','all'],b''.join(block))
        z=q.stderr.decode().strip().splitlines()[-1].split()
        assert z[0]=='END' and z[5]=='FIN' and z[7]=='EXT' and z[9]=='SURV' and z[11]=='GUARDS' and z[14]=='FULL'
        assert int(z[1])==len(block) and all(int(z[v])==0 for v in (2,3,10,12,13,15)) and q.stdout==b'',(k,z)
        return [int(z[i]) for i in (1,4,6,8,16)]
    sums=[0]*5
    with ThreadPoolExecutor(max_workers=max(1,args.jobs)) as ex:
        for k,z in zip(ids,ex.map(shard,ids)):
            sums=[a+b for a,b in zip(sums,z)]
            print('shard',k//32,k,k+z[0],*z,flush=True)
    assert len(ids)==201 and sums==[6404,1563241,281493,226382,400616],sums
    print('TOTAL roots/search-nodes/negative-stars/induced-stars/full-wing-graphs',*sums,'open 0',flush=True)
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp);run()

