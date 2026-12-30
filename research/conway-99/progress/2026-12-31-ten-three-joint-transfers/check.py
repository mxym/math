from pathlib import Path
from itertools import islice,product,permutations,chain
import os,re,sys,subprocess,tempfile,json,hashlib
import numpy as np
HERE=Path(__file__).resolve().parent
manifest=json.loads((HERE/'manifest.json').read_text())
def dirs(key,arg):
 def isok(p):return all((p/f).is_file()and hashlib.sha256((p/f).read_bytes()).hexdigest()==h for f,h in manifest[key].items())
 if arg:
  if not isok(arg):raise SystemExit('Missing or mismatched '+key+' dependency')
  return arg
 pp=[p for p in HERE.parent.iterdir() if p.is_dir() and isok(p)]
 if len(pp)!=1:raise SystemExit('Provide explicit upstream directories')
 return pp[0]
args=sys.argv[1:];read_dir=lambda:Path(args.pop(0)).resolve() if args and Path(args[0]).is_dir() else None
b=dirs('sources',read_dir());trd=dirs('transfers',read_dir())
sys.path[:0]=[str(b),str(trd)]
from replay import text,gram,neg,matchings,COUNTS,parents,board
import transfer as tr
def build(d):
 for n in ['third','ocorr4','roster','solver','xyopt']:
  src= (HERE/'joint.cc' if n=='solver' else trd/'xyopt.cc' if n=='xyopt' else b/(n+'.cc'))
  subprocess.run(['g++','-O3','-std=c++17','-I',str(b),str(src),'-o',str(d/n),*(['-lgmpxx','-lgmp']if n=='solver'else[])],check=True)
def maketable(j,rr,E,file):
 buf=[]
 for pr in tr.profiles(3):
  reason,z=tr.att(3,j,rr,pr,E)
  if z is None:buf.extend((*pr,0));continue
  ii,u,h,di,x,y,fg,ee=z
  buf.extend((*pr,len(ii),*np.c_[ii,u,h].ravel(),*ee.ravel()))
 file.write_text(text(buf))
def run(d,j,rr,assert_zero):
 S,N,G=board(rr);s=np.asarray(S);n=np.asarray(N);g=np.asarray(G);l=len(n)
 def call(k,data,*args):
  return subprocess.run([str(d/k),*map(str,args)],input=data,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 o=call('third',text([l,*g.ravel(),*np.c_[n,s].ravel()])).stdout.split();assert o[0]=='LIVE' and len(o[2])==l*(l+1)//2
 eb=np.zeros((l,l),int);eb[np.tril_indices(l)]=list(map(int,o[2]));eb+=np.tril(eb,-1).T
 tfile=d/f"xfer-{j}.txt";maketable(j,rr,eb,tfile)
 sites=np.repeat(range(l),n);ss=s[sites];ww=ss[:,4:].sum(1)-ss[:,:4].sum(1);O=np.flatnonzero(ww%2);t=sum(ww[O]==1);assert len(O)==10 and t==3
 flo=text([l,*(v for k in range(l)for v in [n[k],neg(s[k,:4]),neg(s[k,4:]),0]),*eb[np.ix_(sites,sites)].ravel()])
 reg=d/f'i-{j}.txt';reg.write_text(call('roster',flo,1).stdout);ext=d/f'o-{j}.txt';ext.write_text(call('roster',flo,0).stdout);inv=d/f'inv-{j}.txt';I=np.flatnonzero(ww==-2);assert list(I[:4])==list(range(4,8))and len(I)==20
 ix=sites[O];tdata=text([*(v for k in O for v in [neg(ss[k,:4]),0,ww[k],neg(ss[k,4:])]),*eb[np.ix_(ix,ix)].ravel()])
 out=call('ocorr4',tdata);ps={k for k,i in enumerate(O)if ww[i]==1};pairs=[(i,k)for i in range(10)for k in range(i)];eq={};[eq.setdefault(a,[]).append(k)for k,a in enumerate(ix)]
 maps=[dict(zip(sum(eq.values(),[]),sum((list(a)for a in p),[])))for p in product(*[permutations(t)for t in eq.values()])]
 pre=[[pairs.index(tuple(sorted((p[a],p[b]),reverse=True)))for a,b in pairs]for p in maps];words=[[],[],[]]
 for line in out.stdout.splitlines():
  _,wd=map(int,line.split());es=[k for k in range(45)if wd>>k&1];e=len(es);cr=sum((pairs[k][0] in ps)!=(pairs[k][1] in ps)for k in es)
  k2=4*t-10+e//2-cr
  if k2 not in (0,2,4):continue
  if wd==min(sum(1<<pm[k]for k in es) for pm in pre):words[k2//2].append(wd)
 assert tuple(map(len,words))==COUNTS[j];assert all(len(set(x))==len(x)for x in words)
 mats=matchings(ss,sites,I,eb);tot=[0,0,0];print(j,'O domain',COUNTS[j],'I orbits',len(mats),flush=True)
 for k,edges in enumerate(mats):
  W=sorted(words[len(edges)])
  if not W:continue
  H=gram(ss,g,I,edges)
  if H is None:tot[0]+=len(W);print(j,k,edges,'fixed negative Gram',len(W),flush=True);continue
  inv.write_text(H);sol=call('solver',flo+text([len(edges),*chain.from_iterable(edges),len(W),*W]),reg,2000000,ext,inv,tfile)
  print(j,k,edges,sol.stderr.strip(),flush=True)
  if sol.stdout:print(j,k,'unresolved rows or budgets',len(sol.stdout.splitlines()),sol.stdout[:250],flush=True)
  m=re.search(r'([0-9]+) exact impossible / ([0-9]+) extends / ([0-9]+) budget',sol.stderr);assert m;z=tuple(map(int,m.groups()));assert sum(z)==len(W)
  if assert_zero:assert z==(len(W),0,0)and not sol.stdout
  tot=[a+b for a,b in zip(tot,z)]
 return tot
if __name__=='__main__':
 target=list(map(int,args)) or list(map(int,manifest.get('targets',{})))
 assert target and all(j in COUNTS for j in target)
 d0=Path.cwd();PP={j:r for j,r in enumerate(islice(parents(3),max(target)+1))if j in target}
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp);build(d);os.chdir(d);z=[0,0,0]
  for j in target:
   x=run(d,j,PP[j],True);print('PARENT',j,*x,flush=True)
   if str(j) in manifest.get('targets',{}):assert x==[manifest['targets'][str(j)],0,0]
   z=[a+b for a,b in zip(z,x)]
  os.chdir(d0);print('END',target,*z,flush=True)
