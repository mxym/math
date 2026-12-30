from pathlib import Path
import base64,gzip,json,subprocess,sys,os,runpy,itertools,tempfile
P=Path(__file__).resolve().parent
def read_parts(p,pre):
 return json.loads(gzip.decompress(b''.join(base64.b64decode(x.read_text().strip(),validate=True)for x in sorted(p.glob(pre+'*.b64')))))
def proof(FR,PH,AT,NW,W):
 # All independent dependencies are imported only for their published deterministic exact verifier steps.
 a=runpy.run_path(str(AT/'verify.py'));p=runpy.run_path(str(PH/'verify.py'));v=runpy.run_path(str(NW/'verify.py'))
 left=json.loads((W/'left-12.json').read_text());assert len(left)==1;row,m=left[0];g=a['gnum'](row);assert g==10504752583200295200
 B,L,U=zip(*(map(int,z.split(':'))for z in m.split()));A=v['props'](g,B,12);assert list(B)==A[1] and len(a['detbasis'](A[0]))==9;A[2][:]=U
 w=read_parts(AT,'price-');roots,final=w['roots'];assert len(roots)==100 and final is None;s0=[]
 for j,wit in roots:assert A[2][j]>0;s0.append(v['check'](A,j,wit));A[2][j]=0
 B0=[b for b,hi in zip(B,A[2])if hi];assert len(B0)==52
 # At r=9 with three remaining steps to rank12, and r=9 with four remaining steps to rank13, the first extension MUST increase rank.
 angles=a['admissible'](A[0],12);rw=dict(w['angles']);assert len(rw)==152 and set(rw)==set(angles);keep=[]
 for k in angles:
  X=v['props'](g|(k<<66),B0+[b|4096 for b in B0],13)
  if rw[k]is None:keep.append(k)
  elif rw[k]=='nonpsd':assert X is None
  else:s0.append(v['check'](X,None,rw[k]))
 assert len(keep)==10
 S=set()
 for news in itertools.combinations_with_replacement(sorted(keep),4):
  for edges in range(64):
   z=g
   for j,new in enumerate(news):
    k=12+j;tail=(edges>>(j*(j-1)//2))&((1<<j)-1);z|=(new|(tail<<12))<<(k*(k-1)//2)
   S.add(z)
 assert len(S)==45760
 cc=os.environ.get('CXX','c++')
 for src,out,flags in ((P/'attach.cpp','ext16',['-I'+str(FR)]),(PH/'station.cpp','stat16',[]),(P/'cube.cpp','cubes',[])):
  subprocess.run([cc,'-O3','-std=c++17',*flags,src,'-o',W/out],check=True)
 inp=''.join(f'{z>>64} {z%(1<<64)}\n'for z in sorted(S)).encode()
 e=subprocess.run([W/'ext16','16'],input=inp,capture_output=True,check=True);assert e.stderr.strip()==b'attach16 input45760 PSD23178 canon753'
 k=subprocess.run([W/'stat16','16'],input=e.stdout,capture_output=True,check=True);head=[s[5:]for s in k.stderr.decode().splitlines()if s.startswith('PASS ')];marks=k.stdout.decode().splitlines()
 assert k.stderr.decode().splitlines()[-1]=='low-rank 0 interval 164 preserved 589'and len(head)==len(marks)==589
 cf=W/'cube52-verified.txt';cf.write_text(row+'\n'+' '.join(map(str,B0))+'\n')
 inp=''.join(f'{i} 16 {s} {len(m.split())} '+m.replace(':',' ')+'\n'for i,(s,m)in enumerate(zip(head,marks)))
 z=subprocess.run([W/'cubes',cf],input=inp.encode(),capture_output=True,check=True);rows=z.stdout.decode().splitlines()
 wt=read_parts(P,'prices-');assert len(rows)==589 and set(wt)==set(head);stats=[];direct=0;subs=0;emb=0
 for i,(s,m,r)in enumerate(zip(head,marks,rows)):
  ix,n,nn,forced,seen,*sel=map(int,r.split());labels=m.split();assert ix==i and n>=1 and nn>=n and seen==len(sel)==len(set(sel)) and all(0<=u<len(labels) for u in sel)
  subs+=n;emb+=nn;w0=wt[s]
  if forced or not sel:assert w0=='INTERVAL';direct+=1
  else:
   assert isinstance(w0,list)and w0;stats.append(p['check'](s,' '.join(labels[j]for j in sel),w0,16))
 print('PASS cube base: 100 rooted + 142 attachment exclusions, certified terms',sum(i[0]for i in s0))
 print('PASS full cube channel: 45760 -> 23178 -> 753 -> 589 -> 0; actual cube copies',subs,'embeddings',emb,'interval',direct,'prices',len(stats),'terms',sum(x for x,y in stats),'min gap',min(y for x,y in stats))
if __name__=='__main__':proof(*[Path(x).resolve()for x in sys.argv[1:6]])
