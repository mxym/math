from pathlib import Path
import os,sys,subprocess,tempfile
base=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else base.parent/'2027-01-02-native028-exceptional-path-ratio'
sys.path.insert(0,str(base));import twostrips as T
sys.path.insert(0,str(up))
import geometry as G
def multi(e,ls,rs,which,exe,expected):
 P=G.partials(e,ls,rs);n=2*e-len(ls)
 def hits(s,ids,op):
  for j in ids:
   a=[(v>>(3*j))&7 for v in s]
   if not any(sorted((a[i],a[k]))==[0,1] for i,k in G.layout(e,len(op))[:2*len(op)]):return False
  return True
 C=[s for s in P if hits(s,[j for j,t in enumerate(ls)if t==0],rs)and(not which or hits(G.trfull(s,n),[j for j,t in enumerate(rs)if t==0],ls))]
 if len(rs)==1:
  data=''.join(' '.join(map(str,s))+' 0\n' for s in C);v=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True)
  assert v.stderr.splitlines()==['seeds 7056','0 0 3 137888','0 0 4 665600','1 0 4 41728']
  rows=[list(map(int,l.split()))[:-2]for l in v.stdout.splitlines()]
 else:
  rows=[]
  for s in C:
   for b in range(16):
    a=list(s);a[6]|=(b&3)<<6;a[7]|=(b>>2)<<6;rows.append(a)
 ct=G.scan(e,ls,rs,rows)
 actual=(len(P),len(C),len(rows),*ct[:3]);print('PORT',ls,rs,actual,flush=True);assert actual==expected
def two(exe):
 for e,d,sizes in [(4,2,(96,1168,92,8)),(5,2,(184,4768,0,0)),(5,3,(914,14160,256,0))]:
  ds=T.strips(e,0);gs=T.strips(e,1)
  ls,_=T.go(e,d,ds,gs);rows=[' '.join(map(str,(n,i,t,*a[2],*b[2])))for n,(a,b,i,t)in enumerate(ls)]
  data=f'{len(rows)} {e} {d}\n'+'\n'.join(rows)+'\n'
  r=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True)
  lines=r.stdout.splitlines()
  assert len(lines)==len(ls)
  sm=[0,0,0]; live=[]
  for n,line in enumerate(lines):
   ty,ix,*s=line.split();assert ty=='TAG' and int(ix)==n and len(s)==3
   s=list(map(int,s));assert s[0]>=s[1]>=s[2]>=0
   for j in range(3):sm[j]+=s[j]
   if s[2]:
    a=ls[n][0][2];path=T.m.P
    assert not any(sorted((a[u],a[v]))==[0,1]for u,v in path)
    live.append(n)
  assert (len(ls),*sm)==sizes
  assert live==([27,92]if e==4 else [])
  tail=r.stderr.rstrip().split()
  assert tail[0]=='FULL';full=list(map(int,tail[1:]))
  print('TWO',e,d,(len(ls),*sm),full,flush=True)
  assert full==([48,3864,0,1840,2024,0] if e==4 else [0]*6)
with tempfile.TemporaryDirectory() as wd:
 def compile(src):
  exe=Path(wd)/src.stem
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(src),'-o',str(exe)],check=True);return exe
 two(compile(base/'two.cpp'))
 exe=compile(up/'complete.cpp')
 multi(5,(0,1),(0,1),1,exe,(7656,4368,69888,224,0,0))
 multi(5,(0,1),(1,),0,exe,(21368,7056,41728,0,0,0))
 multi(5,(0,1),(1,1),0,exe,(9632,6144,98304,2688,0,0))
 print('PASS equality impossible at positive nonmissing stock, sole ordinary source impossible at Q<=3, and F1/Q3 excluded')

