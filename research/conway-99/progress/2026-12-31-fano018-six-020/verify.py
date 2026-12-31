"""From scratch: node, a C++17 compiler and Python 3. No package install."""
import array,hashlib,json,pathlib,shutil,struct,subprocess,sys,tempfile
here=pathlib.Path(__file__).resolve().parent
expected={
'fn6tags.bin':'f45da7fe43e1ece50b20f0a46e9733b1bf8e284dffe0a8111701866783a085e7',
'fn6iso.txt':'fbc38d8da6ed9dbc6813eecfe20c956c052e5148bcfc9962cbeb8bb283bdd8c7',
'fn6row.fast':'39c3517b9f7227649a3b5af89b75d49fb1b1db6515d9cb0bd1003fd34d30e2b0',
'fn6roles.bin':'84f92e409f6b5da881cd5fe21d387fe7a7d41bff550728d352fd7be1cc95a07f',
'fn6roles.bin.keys':'4771b4b66dba5006871ab9cacefe0230ba5fb808882be5a1c174c87dfbdac8a7',
}
assert sys.byteorder=='little'
with tempfile.TemporaryDirectory(prefix='fano-six-020-') as td:
 d=pathlib.Path(td)
 def call(*cmd,**kw):return subprocess.run(cmd,cwd=d,check=True,**kw)
 for p in ('glue','iso','owners','triples'):
  call('c++','-O3','-std=c++17',str(here/(p+'.cpp')),'-o',str(d/p))
 call('node',str(here/'cat18.cjs'),stdout=subprocess.DEVNULL)
 assert (d/'core18.json').read_bytes()==(here/'core18.json').read_bytes()
 boards=json.loads((d/'core18.json').read_text());assert len(boards)==26
 cp=call(str(d/'glue'),'0','26','fn6tags.bin',input=('\n'.join(' '.join(map(str,s))for s in boards)+'\n').encode(),stderr=subprocess.PIPE)
 assert cp.stderr.splitlines()[-1]==b'core 25: 431 664 97677000 1276148 236200'
 with (d/'fn6iso.txt').open('wb') as out:call(str(d/'iso'),'fn6tags.bin',stdout=out)
 wcount=[0]*3
 with (d/'fn6tags.bin').open('rb')as inp,(d/'fn6row.fast').open('w')as out:
  for line in (d/'fn6iso.txt').read_text().splitlines():
   i,m=map(int,line.split());inp.seek(108*i);tag,*G=struct.unpack('<27I',inp.read(108))
   w=sum(1<<j for j in range(14,26)if not (G[j]&16383));assert w.bit_count()in(0,2)
   if any((w>>j)&1 and G[j]&w for j in range(14,26)):
    wcount[0]+=1;continue
   wcount[1+w.bit_count()//2]+=1;print(i,m,file=out)
 assert wcount==[24136,5805,12169]
 call(str(d/'owners'),'fn6row.fast','fn6roles.bin')
 for fn,sha in expected.items():assert hashlib.sha256((d/fn).read_bytes()).hexdigest()==sha,fn
 cp=call(str(d/'triples'),stdout=subprocess.PIPE)
 print(cp.stdout.decode(),end='');assert cp.stdout==(here/'terminal.txt').read_bytes();print('PASS: complete all-rank all-palette cap two. No H2, rank, LP or rank-sieve step.')
