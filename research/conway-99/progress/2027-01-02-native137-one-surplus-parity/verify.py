from pathlib import Path
import os,sys,tempfile,subprocess
root=Path(__file__).resolve().parent;sys.path.insert(0,str(root))
up=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else root.parent/'2027-01-02-native028-exceptional-path-ratio'
sys.path.insert(0,str(up))
import geometry as G, three as S,two as T
def high(exe):
 for e,ls,rs in [(4,(0,0),(1,)),(5,(0,0),(1,)),(5,(0,0),(0,1))]:
  ps=S.partials(e,ls,rs)
  if e==4:rows=ps;nuse=(16,16,16)
  elif len(rs)==1:
   src=''.join(' '.join(map(str,s))+' 0\n'for s in ps)
   out=subprocess.run([str(exe)],input=src,text=True,capture_output=True,check=True)
   assert out.stderr.splitlines()==['seeds 12024','0 0 2 62968','0 0 3 770504','1 0 3 624']
   rows=[list(map(int,l.split()))[:-2]for l in out.stdout.splitlines()];nuse=(12024,624,0)
  else:
   rows=[]
   for s in ps:
    for v in range(16):
     a=list(s);a[6]|=(v&3)<<6;a[7]|=(v>>2)<<6;rows.append(a)
   nuse=(5608,89728,680)
  # All paths, including S, have the same 14-site opposite histogram.
  ct=G.scan(e,(0,)*len(ls),(0,)*len(rs),rows)
  assert (len(ps),len(rows),ct)==(*nuse[:2],[nuse[2],0,0,0])
def pair(exe):
 for e,d,expected in [(4,2,(168,560,0,0)),(5,2,(302,576,0,0)),(5,3,(1686,2368,0,0))]:
  ls,_=T.go(e,d,T.strips(e,0),T.strips(e,1))
  src=f'{len(ls)} {e} {d}\n'+'\n'.join(' '.join(map(str,(n,i,t,*a[2],*b[2])))for n,(a,b,i,t) in enumerate(ls))+'\n'
  out=subprocess.run([str(exe)],input=src,text=True,capture_output=True,check=True);lines=out.stdout.splitlines()
  ct=[0]*3;assert len(ls)==len(lines)
  for j,line in enumerate(lines):
   t,ix,*s=line.split();assert t=='TAG' and int(ix)==j and len(s)==3
   s=list(map(int,s));assert s[0]>=s[1]>=s[2]>=0
   for k in range(3):ct[k]+=s[k]
  print('PATHFAULT',e,d,len(ls),ct,flush=True);assert (len(ls),*ct)==expected
def stocks():
 ans=[]
 # Delta-3(I+Q)=1 => k=0, complete count g0=0; G137+(Q-q)+g2=1.
 for uk in range(2):
  for q in range(6):
   for g2 in range(2):
    if uk+(5-q)+g2!=1:continue
    for g1 in range(26-g2):
     g3=25-g1-g2;all_wing=3*g3+g2+2*q
     # With no defects / a single X / a single S, ordinary sources cannot occur.
     if all_wing%2==0:ans.append((uk,q,g2,g1))
 assert ans and all(x[-1]%2 for x in ans) and {x[:3] for x in ans}=={(0,4,0),(1,5,0),(0,5,1)}
 assert not [x for x in ans if x[-1]==0]
with tempfile.TemporaryDirectory() as wd:
 def compile(src):
  exe=Path(wd)/src.stem
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(src),'-o',str(exe)],check=True);return exe
 stocks();pair(compile(root/'core.cpp'));high(compile(up/'complete.cpp'))
 print('PASS all three cases of slack one: F=1,N=752,Q=5 impossible')

