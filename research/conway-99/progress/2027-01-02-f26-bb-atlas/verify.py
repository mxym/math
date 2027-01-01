import os,sys,subprocess,tempfile,hashlib,pathlib,collections
D=pathlib.Path(__file__).resolve().parent
a,b=(0,786) if len(sys.argv)==1 else map(int,sys.argv[1:])
assert 0<=a<=b<=786
raw=subprocess.check_output([sys.executable,'-IB',str(D/'charts.py')])
rows=raw.decode('ascii').splitlines(); assert len(rows)==786
ids=[list(map(int,x.split()[:3]))for x in rows]
assert len(set(x[0]for x in ids))==722 and len({tuple(x)for x in ids})==786
assert collections.Counter(x[2] for x in ids)=={6:534,5:180,4:72}
assert hashlib.sha256(raw).hexdigest()=='190bf243a0a3b8133e60c112667daa7f88309c5d516c03bcfefab05fbd8983cd'
with tempfile.TemporaryDirectory() as td:
 exe=pathlib.Path(td)/'f'
 subprocess.run(['g++','-std=c++17','-O3','-mpopcnt',str(D/'full.cpp'),'-o',str(exe)],check=True)
 inp=pathlib.Path(td)/'input.txt';inp.write_text('\n'.join(rows[a:b])+'\n')
 with inp.open() as src:p=subprocess.Popen([str(exe),'0',str(b-a),'0'],stdin=src,stdout=subprocess.PIPE,text=True)
 sums=[0]*4;n=a
 for line in p.stdout:
  v=list(map(int,line.split()));assert len(v)==32 and v[0]==n-a and v[1:4]==ids[n] and v[5:7]==[0,0]
  assert v[7]==sum(v[11:]) and v[11]==1
  for j in range(4):sums[j]+=v[7+j]
  print(n,*v[1:11],flush=True);n+=1
 assert p.wait()==0 and n==b
print('FULL' if (a,b)==(0,786) else 'SHARD ONLY',a,b,sums)
