"""Cold rebuild; no stored tables needed. Optional --gram replays the entire verified intermediate."""
import os,sys,hashlib,subprocess,tempfile,runpy
from pathlib import Path
H = Path(__file__).resolve().parent
HASH = ['fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567','6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7','7790282ab7eb0ea0baf7e7ef6a570ec7589038a1f698265c92f01922223aa0eb']
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for a in iter(lambda:f.read(1<<20),b''):h.update(a)
    return h.hexdigest()
def main():
    assert len(sys.argv)==1 or sys.argv[1:]==['--terminal'] or len(sys.argv)==3 and sys.argv[1] in ('--gram','--staged')
    with tempfile.TemporaryDirectory() as td:
        d=Path(td); gram=d/'gram.txt'
        def build(s):
            target=d/s
            subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17',str(H/(s+'.cpp')),'-o',str(target)],check=True)
            return target
        def terminal(keys):
            declared=(H/'terminal-keys.txt').read_bytes()
            assert keys.splitlines()==declared.splitlines()
            nk=len(keys.splitlines()); export=build('terminalRows'); f=d/'terminal.rows'
            with f.open('wb') as out:
                z=subprocess.run([str(export),str(nk)],input=keys,stdout=out,stderr=subprocess.PIPE,check=True)
            assert z.stderr.rstrip().splitlines()[-1] == f'total {nk} five boards 0'.encode()
            # The exporter deliberately visits EVERY assignment rather than breaking on the first.
            use=runpy.run_path(str(H/'terminal.py'))['check']
            out=d/'terminal.sets'
            with out.open('w')as r: counts,summary=use(f,r)
            assert len(counts)==nk and all(not yes for k,yes,rank in summary)
            assert out.read_bytes()==(H/'terminal-sets.tsv').read_bytes()
            print('PASS: terminal matrices =',sum(counts.values()),'; all are non-PSD.')
        if sys.argv[1:]==['--terminal']:
            terminal((H/'terminal-keys.txt').read_bytes());return
        if len(sys.argv)==1:
            src=Path(os.devnull)
            for n,(s,args) in enumerate([('atlas',[]),('wires',['save']),('gram',['0','100000','save'])]):
                target=d/(s+'.txt');exe=build(s)
                with src.open('rb') as inp,target.open('wb') as out:subprocess.run([str(exe),*args],stdin=inp,stdout=out,check=True)
                assert sha(target)==HASH[n];src=target
            runpy.run_path(str(H/'audit.py'))['check'](d/'wires.txt')
        else:gram=Path(sys.argv[2])
        assert sha(gram)==HASH[2]
        with gram.open('rb') as f: assert sum(1 for a in f if len(a.split())==5)==1389170
        # Work on bounded chunks; incomplete chunks, extra records, timeouts, signals do not pass.
        from itertools import islice
        clean=build('clean5');pair=build('necessaryPair')
        def call(exe,rows,typ):
            n=len(rows.splitlines())
            if not n:return b''
            rs=subprocess.run([str(exe),str(n)],input=rows,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
            assert rs.stderr.splitlines()[-1]==f'total {n} {typ} boards {len(rs.stdout.splitlines())}'.encode()
            assert all(len(s.split())==5 for s in rs.stdout.splitlines())
            return rs.stdout
        def chunks(exe,fn,typ,chunk=50000):
            outputs=[];total=0
            with open(fn,'rb') as f:
                while True:
                    rows=b''.join(islice(f,chunk))
                    if not rows:break
                    out=call(exe,rows,typ);total+=len(rows.splitlines());outputs.append(out)
                    print(exe.name,total,sum(z.count(b'\n') for z in outputs),flush=True)
            return b''.join(outputs),total
        if sys.argv[1:2]==['--staged']:
            dom,n=chunks(pair,gram,'pair')
            assert n==1389170 and dom.count(b'\n')==454414 and hashlib.sha256(dom).hexdigest()=='5f578af4c722de352592de6b69557799b2e6c72feea42b409f8881921272ba29'
            lines=dom.splitlines(keepends=True);weak=build('weakFive');out=b''
            for ix,line in enumerate((H/'fiveparts.sha256').read_text().splitlines()):
                lo,hi,sh=line.split();lo,hi=int(lo),int(hi)
                rows=b''.join(lines[lo:hi]);assert len(rows.splitlines())==hi-lo and hashlib.sha256(rows).hexdigest()==sh
                fn=d/f'interval-{ix}';fn.write_bytes(rows)
                mid,number=chunks(weak if ix==0 else clean,fn,'five')
                assert number==hi-lo
                if ix==0:
                    assert mid==(H/'five370.prefix.keys').read_bytes()
                    mid=call(clean,mid,'five')
                out+=mid
        else:
            # The pure 5-row test omits the pair's four short-difference tests.
            # Intersect their necessary survivors; swapping order of these whole-chart filters is harmless.
            raw,n=chunks(clean,gram,'five');assert n==1389170
            print('pure five survivors before necessary pair check:',len(raw.splitlines()),flush=True)
            out=call(pair,raw,'pair')
        terminal(out)
        print('PASS: all 1,389,170 original charts covered; no realizable five-clean-square assignment.')
if __name__=='__main__':main()
