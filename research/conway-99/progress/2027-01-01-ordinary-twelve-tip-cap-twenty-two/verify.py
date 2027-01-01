from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,argparse,sys,hashlib
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from domains import domains
from recheck import replay
def test(args,td):
    boards=domains()
    assert len(set(boards))==len(boards)==19
    td=Path(td).resolve();td.mkdir(parents=True,exist_ok=True)
    x=td/'verify-rigid'
    subprocess.run(['g++','-O3','-march=native','-std=c++17',str(D/'complete.cpp'),'-o',str(x)],check=True)
    lines=[]
    for i in range(*args.range):
        uv,M=boards[i];ma=[next((a+b-t for a,b in M if t in (a,b)),-1)for t in range(12)]
        data=' '.join(map(str,(*uv,*ma)))+'\n'
        out=subprocess.run([str(x)]+(['--literal']if args.literal else []),input=data,text=True,capture_output=True,check=True).stdout.splitlines()
        assert not any(t.startswith('MODEL')for t in out)
        assert out[-1].split()[0:3]==list(map(str,uv))+['total']
        stat=list(map(int,out[-1].split()[3:]));assert len(stat)==7 and stat[-1]==0
        F=[r for r in out[:-1]if r.startswith('BOARD ')]
        assert len(F)==len(set(F))==stat[3] and len(F)==len(out)-1
        for r in F:
            _,a,b,*code=r.split();H=tuple(int(s,16)for s in code);assert len(H)==12
            replay(M,uv,H,(int(a),int(b)))
        sha=hashlib.sha256((''.join(line+'\n' for line in sorted(F))).encode()).hexdigest()
        res=' '.join(map(str,(i,*stat,sha)));print(res,flush=True);lines.append(res)
        if not args.record:
            expected=(D/'ledger.tsv').read_text().splitlines()[i].split()
            # A literal run may generate more initial graphs, but must recover
            # precisely the same certified survivor list, not merely zero leaves.
            assert res.split()[-1]==expected[-1] and res.split()[4:]==expected[4:]
        if args.keep:(td/f'board-{i:02}.tsv').write_text('\n'.join(F)+'\n')
    if args.record:Path(args.record).write_text('\n'.join(lines)+'\n')
    print('PASS',*args.range,flush=True)
if __name__=='__main__':
    P=argparse.ArgumentParser();P.add_argument('--range',nargs=2,type=int,default=[0,19]);P.add_argument('--workdir');P.add_argument('--literal',action='store_true');P.add_argument('--keep',action='store_true');P.add_argument('--record');a=P.parse_args()
    assert 0<=a.range[0]<a.range[1]<=19
    if a.workdir:test(a,a.workdir)
    else:
        with TemporaryDirectory()as td:test(a,td)
