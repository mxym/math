#!/usr/bin/env python3
import base64,hashlib,json,lzma,os,pathlib,subprocess,sys,tempfile
here=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from phases import hub,valid
def run(*cmd,**kw):return subprocess.run(cmd,check=True,**kw)
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp)
 for name in ('blind','filter','columns'):run('g++','-std=c++17','-O2',str(here/(name+'.cpp')),'-o',name)
 run(sys.executable,'-IB',str(here/'decks.py'))
 with open('raw','w')as f:run('./blind',input='7 28 96 1 1 1 2 2\n',text=True,stdout=f)
 assert len(open('raw').readlines())==17394
 run(sys.executable,'-IB',str(here/'can.py'),'h','raw','blindh7.can')
 assert sha('blindh7.can')=='348e8aa7bb8b362a83cb1690d1c5f109e81b215593b00903926244e51a0c919f'
 P=[list(map(int,s.split()))for s in open('blindh7.can')];assert len(P)==1414
 with open('blindh7.can')as f,open('filtered.log','w')as lg:run('./filter','h','0','1414','shells',stdin=f,stdout=lg)
 assert [int(s.split()[0])for s in open('filtered.log')]==list(range(1414))
 seeds=[tuple(map(int,s.split()))for s in open('shells')]
 assert len(seeds)==len(set(seeds))==295 and len({q[0]for q in seeds})==70
 want={(j,t,k,h):a for j,t,*v in seeds for h in [tuple(v)]for k,a in enumerate(hub(P[j])) if valid(a)}
 assert len(want)==301
 seen=set();cols=0;vmin=10**20
 for f in sorted(here.glob('prices*.b85')):
  for j,t,k,v,n,gap,w in json.loads(lzma.decompress(base64.b85decode(f.read_bytes().strip()))):
   key=j,t,k,tuple(v);assert key in want and key not in seen;seen.add(key)
   x=' '.join(map(str,[t,*want[key],*v,len(w),*w]))+'\n'
   ans=tuple(map(int,run('./columns',input=x,stdout=subprocess.PIPE,text=True).stdout.split()))
   assert ans==(n,gap) and n>0 and gap>0,(key,ans,n,gap)
   cols+=n;vmin=min(vmin,gap)
 assert seen==set(want) and cols==5913901 and vmin==1
 print('PASS full physical cover 1414 -> 70 hosts/295 F,X shells -> 301 phases; 5,913,901 columns; integer gaps all positive (minimum 1).',flush=True)
