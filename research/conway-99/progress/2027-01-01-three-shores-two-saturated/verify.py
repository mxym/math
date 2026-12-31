from pathlib import Path
import json,subprocess as sp,sys,tempfile,os,hashlib
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
def run(cmd,stdin=None,stdout=None):
 with (open(stdin,'rb') if stdin else open(os.devnull,'rb')) as src,(open(stdout,'wb') if stdout else open(os.devnull,'wb')) as dst:
  return sp.run(cmd,stdin=src,stdout=dst,stderr=sp.PIPE,check=True).stderr.decode()
def prepare(W):
 W.mkdir(parents=True,exist_ok=True);os.chdir(W)
 from gframes import canon,graph
 from bbtype import getsig
 from canonbl import read
 from prep39 import prepare as tables
 for nm in ('general','bbfast','psdcore','anypsd','faststar'):run(['g++','-std=c++17','-O3',str(HERE/(nm+'.cpp')),'-o',nm])
 run([sys.executable,'-IB',str(HERE/'orbits.py')])
 s=run(['./general','0','330','2'],stdout='g2.rows')
 assert s.split()==['e=2','RANGE','0','330:','415800','19742','788193','15700','15606']
 fs=canon(2);assert len(fs)==2600
 nr=nt=np=0
 with open('parents.in','w') as out:
  for i,f in enumerate(fs):
   d=graph(f)[21:,21:]
   if max(d.sum(axis=1))!=1:continue
   h,r=getsig(f)
   if max(h[:4])>2 or h[:4].count(2)!=2:continue
   nr+=1;tab=read(i,' '.join(map(str,f)));nt+=len(tab)
   for row in tables(f,tab):print(*row,file=out);np+=1
 assert (nr,nt,np)==(502,25187,16566)
 print('PREPARED',nr,nt,np,flush=True)
def shards(W,lo,hi):
 os.chdir(W);expected=json.loads((HERE/'expected.json').read_bytes())
 by=[[] for _ in range(128)]
 for l in Path('parents.in').read_bytes().splitlines(True):by[int(l.split(None,2)[1])%128].append(l)
 for k in range(lo,hi):
  a=Path(f'{k:03d}.a');b=Path(f'{k:03d}.b')
  data=b''.join(by[k]);a.write_bytes(data);s=expected[k]
  assert len(by[k])==s['input'] and hashlib.sha256(data).hexdigest()==s['sha']
  R=[]
  for cmd in [['./bbfast','show'],['./psdcore','0']]+[cmd for i in range(4) for cmd in (['./faststar',str(i),'show'],['./anypsd',str(i+1),'size'])]:
   text=run(cmd,a,b).splitlines()
   if cmd[0]=='./bbfast':r=[len(text)]+[sum(int(l.split()[j]) for l in text) for j in (2,3)]
   else:
    assert len(text)>0 and text[-1].startswith('END ');r=list(map(int,text[-1].split()[1:]))
   R.append(r);a,b=b,a
  assert a.stat().st_size==0 and R==s['steps'],(k,R,s)
  Path(f'{k:03d}.checked').write_text(json.dumps(R));a.unlink();b.unlink()
  print('SHARD',k,'39',R[0][-1],'end1',R[3][-1],'end2',R[5][-1],'end3',R[7][-1],'end4',R[9][-1],flush=True)
def collect(W):
 R=[json.loads((W/f'{k:03d}.checked').read_bytes()) for k in range(128)]
 S=[list(map(sum,zip(*(r[i] for r in R)))) for i in range(10)]
 print('TOTAL',S)
 assert [s[-1] for s in S[1::2]]==[196727,17017,1,0,0]
 assert [s[2] for s in S[2::2]]==[47224,24,0,0]
 print('PASS: two saturated ends cannot occur in the double matching.',flush=True)
if len(sys.argv)==1:
 with tempfile.TemporaryDirectory() as d:
  W=Path(d);prepare(W);shards(W,0,128);collect(W)
else:
 mode=sys.argv[1];W=Path(sys.argv[2]).resolve()
 if mode=='--prepare':prepare(W)
 elif mode=='--shards':
  lo,hi=map(int,sys.argv[3:]);assert 0<=lo<hi<=128;shards(W,lo,hi)
 elif mode=='--collect':collect(W)
 else:raise ValueError(mode)
