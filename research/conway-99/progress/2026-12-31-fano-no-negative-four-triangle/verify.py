"""From scratch: node, a C++17 compiler and Python 3. No package install."""
import array,hashlib,json,pathlib,shutil,struct,subprocess,sys,tempfile
pkg=pathlib.Path(__file__).resolve().parent
here=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pkg.parent/"2026-12-31-fano018-six-020"
assert (here/"owners.cpp").is_file(), "pass the upstream fano018-six-020 directory as first argument"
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
 for p in ('glue','iso','owners'):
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


 checks={'fn6ff.boards': 'ba54993f0ad40553ca9b4e400060dc7a24afe14a9e668ead0d54ef7ce44d7e1d', 'fn6ff.roles': '5b6fd0f3333f05acb685410056ed995df56144d0b76bbb1a3c6ac1661df674b4', 'fn6ff30.bin': '956be2af8c83f8f8a9f1b5867387b5e031a3d24e8f897270032d57afecb7d9bf', 'fn6ff30.canon': '5da5355fd3f20e12587eaa1e5a04fdd7ca6943aa8fb91718e4fa12368178063a', 'fn6ff.types': 'a0f5d241649dadab1e862289b2d3eee65f0661b7d0a8ed07f1db762bb9233a9f', 'fn6ff30.words': '07e0e2d1884f46f931148c6a5d5248143b746f8684f9627c0f8d766a9989469d'}
 def check(k): assert hashlib.sha256((d/k).read_bytes()).hexdigest()==checks[k],k
 for s in ('fn6ffrole','fn6ffmerge','fn6ffcanon','fn6ffsolve'):
  call('c++','-O3','-std=c++17',str(pkg/(s+'.cpp')),'-o',str(d/s))
 with (d/'fn6ff.boards').open('wb')as out:call(sys.executable,'-IB',str(pkg/'ffpair.py'),stdout=out)
 check('fn6ff.boards')
 with (d/'fn6ff.boards').open('rb')as inp,(d/'fn6ff.roles').open('wb')as out:cp=call(str(d/'fn6ffrole'),stdin=inp,stdout=out,stderr=subprocess.PIPE)
 assert cp.stderr==b'ff 188 match 65 maps 320 roles 236\n';check('fn6ff.roles')
 cp=call(str(d/'fn6ffmerge'),stderr=subprocess.PIPE);print(cp.stderr.decode(),end='',flush=True)
 assert cp.stderr.split()==[b'30624',b'30624',b'17528',b'17528',b'14104'];check('fn6ff30.bin')
 with (d/'fn6ff.types').open('wb')as out:cp=call(str(d/'fn6ffcanon'),stdout=out,stderr=subprocess.PIPE)
 assert cp.stderr==b'14104 labelled -> 170 symmetric physical arrays\n';check('fn6ff30.canon');check('fn6ff.types')
 cp=call(str(d/'fn6ffsolve'),'12',stderr=subprocess.PIPE,stdout=subprocess.PIPE);assert not cp.stdout
 assert cp.stderr==b'170 graphs 33515 columns 302 nodes open 0\n';check('fn6ff30.words');print(cp.stderr.decode(),end='')
 print('PASS: no negative absolute-four Fano triangle; all ranks and palettes.')
