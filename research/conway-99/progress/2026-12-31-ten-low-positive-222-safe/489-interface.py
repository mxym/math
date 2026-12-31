from pathlib import Path as P
import tempfile
import os,sys,subprocess,importlib.util,numpy as np
d=P(sys.argv[1]).resolve();td=tempfile.TemporaryDirectory();A=P(td.name);sys.path.insert(0,str(d));import transfer as g
orig=subprocess.run
def run(exe,inp):return orig([exe],input=inp,text=True,capture_output=True,check=True).stdout.strip()
src=(d/'xyopt.cc').read_text();new=src.replace('q==2&&(g<=24', 'q==2&&(g==24');assert src!=new
f=A/'xyoptnew.cc';f.write_text(new)
for name,c in [('xyoptold',d/'xyopt.cc'),('xyoptnew',f)]:orig(['g++','-O3','-std=c++17',c,'-o',A/name],check=True)
src3=(d/'third.cc').read_text()
assert src3.count('q==2&&(n<=24')==1
safe=A/'third.cc';safe.write_text(src3.replace('q==2&&(n<=24','q==2&&(n==24'))
orig(['g++','-O3','-std=c++17',str(safe),'-o',A/'third'],check=True)
t,j=2,489;r=g.parent(t,j);S,N,G=g.board(r);ln=len(N);inp=' '.join(map(str,[ln,*np.asarray(G).ravel(),*np.c_[N,S].ravel()]))+'\n';out=run(A/'third',inp).split();assert out[0]=='LIVE';E=np.zeros((ln,ln),int);E[np.tril_indices(ln)]=list(map(int,out[-1]));E+=np.tril(E,-1).T
for pr in g.profiles(t):
 ret=[]
 for nm in ['xyoptold','xyoptnew']:
  def call(args,**kwargs):
   assert args==['./xyopt'];return orig([A/nm],**kwargs)
  subprocess.run=call
  try:state,fields=g.att(t,j,r,pr,E)
  finally:subprocess.run=orig
  ret.append((state,None if fields is None else [v.tobytes()for v in fields]))
 a,b=ret;assert a==b;print(pr,a[0],b[0],a==b,flush=True)

td.cleanup()
