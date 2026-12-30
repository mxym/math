from pathlib import Path
import json,base64,gzip,hashlib,sys,subprocess,os,runpy
P=Path(__file__).resolve().parent
def main(F,PH,W):
 A=runpy.run_path(str(P/'angles.py'));check=runpy.run_path(str(PH/'verify.py'))['check']
 def gn(s):u,v=map(int,s.split());return u<<64|v
 def H(n,g):return [[22 if i==j else -5 if g>>(min(i,j)+max(i,j)*(max(i,j)-1)//2)&1 else 4 for i in range(n)]for j in range(n)]
 def encode(S):return ''.join(f'{g>>64} {g%(1<<64)}\n'for g in sorted(S)).encode()
 cc=os.environ.get('CXX','c++');subprocess.run([cc,'-O3','-std=c++17','-I'+str(F),P/'attach.cpp','-o',W/'attach14-last'],check=True);subprocess.run([cc,'-O3','-std=c++17',PH/'station.cpp','-o',W/'physical14-last'],check=True)
 orig=json.loads((W/'left-14.json').read_text());assert len(orig)==5;S=set();nums=[]
 for s,m in orig:
  g=gn(s);r,a=A['admissible'](H(14,g),14);nums.append((r,len(a)));S.update(g|(x<<91)for x in a)
 assert sorted(nums)==sorted([(12,1384),(11,440),(11,556),(11,494),(11,533)]) and len(S)==3407
 E=subprocess.run([W/'attach14-last','15'],input=encode(S),capture_output=True,check=True)
 assert E.stderr.decode().strip()=='attach15 input3407 PSD3407 canon423'
 R=subprocess.run([W/'physical14-last','15'],input=E.stdout,capture_output=True,check=True);L=R.stderr.decode().splitlines();assert L[-1]=='low-rank 0 interval 67 preserved 356'
 H15=[x[5:]for x in L[:-1]];marks=R.stdout.decode().splitlines();assert len(H15)==len(marks)==356
 w=json.loads(gzip.decompress(b''.join(base64.b64decode(x.read_text().strip(),validate=True)for x in sorted(P.glob('prices-*.b64')))))
 assert set(w)==set(H15);stats=[];rest=[]
 for s,b in zip(H15,marks):
  if w[s]is None:rest.append(s)
  else:stats.append(check(s,b,w[s],15))
 assert len(stats)==340 and len(rest)==16
 T=set();last=[]
 for s in rest:
  g=gn(s);r,a=A['admissible'](H(15,g),15);last.append((r,len(a)));T.update(g|(x<<105)for x in a)
 assert sorted(last)==sorted([(13,k)for k in(1,0,1,0,1,0,0)]+[(12,k)for k in(880,1100,842,966,1039,880,1036,935,989)])
 E16=subprocess.run([W/'attach14-last','16'],input=encode(T),capture_output=True,check=True)
 files=E16.stdout;assert len(set(files.splitlines()))==1666 and hashlib.sha256(files).hexdigest()=='4bf4e87a0e75e748d3ac31c21ac4592d43ac7fab9eb5e186c0481a3dfd66a0e7'
 (W/'14-to16.tsv').write_bytes(files)
 print('PASS full fourteen-core attachments: 5 -> 3407 -> 423 -> 356 -> 16; exact terms',sum(z for z,v in stats),'minimum gap',min(v for z,v in stats));print('PASS last label: rank12/13',sorted(last),'raw',len(T),'canonical',1666)
if __name__=='__main__':main(*[Path(x).resolve()for x in sys.argv[1:4]])
