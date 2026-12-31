"""Rebuild both named blocks, then check all agreeing pairs. No optimizer."""
from pathlib import Path as P
import sys,os,subprocess,tempfile,hashlib,json,importlib.util
import numpy as np
own=P(__file__).resolve().parent
old,three,pole,chart,opp,core,seven,diag,outer,join,rest=[P(x).resolve()for x in sys.argv[1:12]]
row=P(sys.argv[12]).resolve()if len(sys.argv)==13 else None
assert len(sys.argv)in(12,13)
sys.path[:0]=list(map(str,(own,diag,old,three)))
import general,sources,rows
from coresI import sectors
from masks import masks
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def run(argv,**kwargs):return subprocess.run(argv,check=True,capture_output=True,**kwargs)
def main(tmp):
 i=2677;sources.IDS=(i,);sources.make(tmp,pole,chart,opp,core,seven,row)
 import cores
 sys.path.insert(0,str(outer))
 matrix=load('extI_columns',outer/'columns.py').matrix
 data=cores.core(i);general.write(tmp,i,rows.prepare(i,cores),rows.deck)
 F,n,E,pool=data;cl=tmp/f'e2class-{i}.in';oldr=np.array(list(map(int,cl.read_text().splitlines()[1].split())))
 W=F[:,4:8].sum(1)-F[:,:4].sum(1);sh=[v for v in range(14)if v<4 or W[oldr[v]]==-2];assert sh==[0,1,2,3,4,7,10,11,12,13]
 np.savetxt(tmp/'perms',E,fmt='%d');allY=list(sectors(i,data));assert len(allY)==39
 excluded={j for ii,j,*_ in json.loads((diag/'witness.json').read_text())if ii==i}|{v[0]for v in json.loads((rest/'prices.json').read_text())[str(i)]}
 for name,src in [('enum',old/'enumerate.cc'),('signs',three/'signs.cc'),('ext',join/'exteriorI.cc'),('join',own/'join.cc'),('strong',own/'strong.cc')]:
  subprocess.run(['g++','-std=c++17','-O3','-I',str(three),'-I',str(join),str(src),'-lgmpxx','-lgmp','-o',str(tmp/name)],check=True)
 totals={}
 for e,ns,ng,sha in [(4,447,2025,'bd16d5836217993ffee5b519f628ca7455c5a0440dfef0cbf2013687539ca0ac'),(5,6908,23711,'ca1fb8086f58b51ccd42278bd0470f3f5041ef29f651c66edb347d6ffc227f83'),(6,6823,25911,'5f57547d6972b6ac5e6b6cfea9080ba56c9e9efbfc353db5b5006f6bf5b0f29e')]:
  if os.environ.get('CONWAY12_EDGE')not in(None,'all',str(e)):continue
  kept=[j for j,v in enumerate(allY)if j not in excluded and e==v[0]]
  assert kept=={4:[23,24,25,26,30],5:[27,28,29,31,32,33,35],6:[36,37,38]}[e]
  a=run([str(tmp/'enum'),str(tmp/f'general-o-{i}.in'),str(tmp/f'uk-{i}.in'),str(cl),str(e)])
  assert len(a.stdout.splitlines())==ng and b'budget 0 'in a.stderr.splitlines()[-1]
  b=run([str(tmp/'signs'),str(cl)],input=a.stdout);assert hashlib.sha256(b.stdout).hexdigest()==sha
  ss=b.stdout.splitlines(keepends=True);assert len(ss)==ns
  records=[];allowed=[]
  for j in kept:
   k,A,wh,*_=allY[j];ix=[list(wh).index(oldr[v])for v in sh]
   assert e==k and all(sum(wh==oldr[v])==1 for v in sh)
   new=[v for v in range(26)if v not in ix]
   bits=A[np.ix_(new,ix)]@(1<<np.array(sh));ne=A[np.ix_(new,new)]@(1<<np.arange(16));records.append([j,int(A[ix[4],ix[5]]),*wh[new],*bits,*ne])
   if e!=4:
    dst=tmp/f'masks-{j}';masks(dst,j,allY[j],E,oldr,sh,matrix);allowed.append(str(dst))
  np.savetxt(tmp/'templates',np.array(records),fmt='%d')
  v1=[0]*5;v2=[0]*5;stopt=[]
  def attempt(src,mode,cap):
   nt=len(src.splitlines());pr=run([str(tmp/'ext'),str(cl),str(e)],input=src)
   (tmp/'oldmasks').write_bytes(pr.stdout)
   out=run([str(tmp/mode),str(cl),str(tmp/'templates'),str(cap),str(tmp/'oldmasks'),str(tmp/'perms'),*allowed],input=src)
   rr=[list(map(int,l.split()))for l in out.stdout.splitlines()];assert len(rr)==nt and all(x[0]==n+1 and x[1]==sum(x[2:5])for n,x in enumerate(rr))
   return rr
  for st in range(0,ns,8):
   sub=ss[st:st+8];res=attempt(b''.join(sub),'join',4000)
   for h,r in enumerate(res):
    v1=[x+y for x,y in zip(v1,r[1:])]
    if r[3]or r[4]:
     t,=attempt(sub[h],'strong',250000)
     assert t[1]==r[1] and t[1]==t[2] and t[3]==t[4]==0,(i,e,st+h,r,t)
     v2=[x+y for x,y in zip(v2,t[1:])];stopt.append(st+h)
   if st%256==0:print('checked',i,e,st,ns,v1,v2,flush=True)
  print('END',i,e,'old',ns,'ordinary',v1,'full',v2,'tails',stopt,flush=True)
  if e==4:assert v1==[1266,1266,0,0,1674]and not stopt
  if e==5:assert v1==[26118,26112,0,6,190609]and v2==[12,12,0,0,50941]and stopt==[6322,6323,6324]
  if e==6:assert v1==[18012,18005,0,7,168288]and v2==[18,18,0,0,89991]and stopt==[134,5715,5849,6046,6306,6354]
  totals[e]=(ng,ns,v1,v2)
 assert totals
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:main(P(tmp))
