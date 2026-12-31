"""All named positive/negative O charts, with the other 16 actual I sites overlaid."""
from pathlib import Path as P
import sys,subprocess,tempfile,hashlib,os,numpy as np,collections,json
own=P(__file__).resolve().parent
old,three,pole,chart,opp,core,seven,diag=map(lambda a:P(a).resolve(),sys.argv[1:9])
row=P(sys.argv[9]).resolve()if len(sys.argv)>9 else None
sys.path[:0]=list(map(str,[diag,old,three]))
import general,sources,rows
from coresI import sectors
def run(out,log=False,**kw):
 return subprocess.run(out,check=True,capture_output=True,**kw)
def check(tmp,options):
 sources.IDS=(2953,);sources.make(tmp,pole,chart,opp,core,seven,row)
 import cores
 i=2953;data=cores.core(i);general.write(tmp,i,rows.prepare(i,cores),rows.deck)
 for name,src in [('enum',old/'enumerate.cc'),('signs',three/'signs.cc'),('ext',own/'exteriorI.cc'),('join',own/'join.cc')]:
  subprocess.run(['g++','-std=c++17','-O3','-I',str(three),str(src),'-lgmpxx','-lgmp','-o',str(tmp/name)],check=True)
 cl=tmp/f'e2class-{i}.in';E=data[2];np.savetxt(tmp/'perms',E,fmt='%d')
 whold=list(map(int,cl.read_text().splitlines()[1].split()));F=data[0];W=F[:,4:8].sum(1)-F[:,:4].sum(1)
 shared=[a for a in range(14)if a<4 or W[whold[a]]==-2];assert shared==[0,1,2,3,4,7,10,11,12,13]
 for e,(kept,raw,sign) in options.items():
  records=[]
  for j,(k,A,wh,*_)in enumerate(sectors(i,data)):
   if j not in kept:continue
   assert e==k and all(sum(wh==whold[h])==1 for h in shared)
   ix=[list(wh).index(whold[r])for r in shared];ext=[h for h in range(26)if h not in ix];assert len(ext)==16
   masks=A[np.ix_(ext,ix)]@(1<<np.array(shared));new=A[np.ix_(ext,ext)]@(1<<np.arange(16));records.append([j,int(A[ix[4],ix[5]]),*wh[ext],*masks,*new])
  assert [r[0]for r in records]==sorted(kept);np.savetxt(tmp/'templates',np.array(records),fmt='%d')
  a=run([str(tmp/'enum'),str(tmp/f'general-o-{i}.in'),str(tmp/f'uk-{i}.in'),str(cl),str(e)])
  assert len(a.stdout.splitlines())==raw and b'budget 0 'in a.stderr.splitlines()[-1]
  b=run([str(tmp/'signs'),str(cl)],input=a.stdout);sig=b.stdout.splitlines(keepends=True);assert len(sig)==sign
  result=[0]*5;so=0
  for start in range(0,len(sig),8):
   s=b''.join(sig[start:start+8]);t=run([str(tmp/'ext'),str(cl),str(e)],input=s);(tmp/'masks').write_bytes(t.stdout);so+=sum(x.startswith(b'SKIP ')for x in t.stdout.splitlines())
   u=run([str(tmp/'join'),str(cl),str(tmp/'templates'),'4000',str(tmp/'masks'),str(tmp/'perms')],input=s)
   ls=[list(map(int,row.split()))for row in u.stdout.splitlines()];assert len(ls)==len(sig[start:start+8])
   for j,row0 in enumerate(ls,1):
    j2,nn,rej,ext1,budget,nodes=row0;assert j2==j and nn==rej and ext1==budget==0,(e,start+j-1,row0)
    result=[a+b for a,b in zip(result,row0[1:])]
   print(i,e,start,len(sig),result,so,flush=True)
  assert result=={4:[681,681,0,0,724],5:[4740,4740,0,0,9657]}[e]
  print('END',i,e,'raw',raw,'signed',sign,'direct26',so,'joined',result,flush=True)
if __name__=='__main__':
 assert len(sys.argv)in(9,10);opts={4:({22,23,25},1605,470),5:({24,26,28,31},8615,2370)};ks=os.environ.get('CONWAY12_EDGE','all')
 if ks!='all':opts={int(ks):opts[int(ks)]}
 with tempfile.TemporaryDirectory()as tmp:check(P(tmp),opts)
