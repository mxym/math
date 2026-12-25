"""Rooted switch prices with exact finite-gauge recovery, actual 042 and ball counts."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
from collections import Counter
from itertools import combinations
from math import comb
import runpy,sys
assert __debug__
root=Path(__file__).resolve().parent
geo=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'2026-12-26-rank38-orthogonal-gram-floor'
if not geo.exists():geo=root.parent/'r38gramfloor'
# Verify explicitly supplied dependencies or use the sibling published threshold package.
if not (geo/'gram.cpp').exists():raise SystemExit('pass path to the f7d4570b native Gram floor package as first argument')
embed=runpy.run_path(str(geo/'embed.py'))['embed']
def L(m,z):
 def T(s,n):
  a,b=divmod(s,n);return n*comb(a,2)+a*b
 return 14*comb(m,2)+(m-1)*z-T(z,2)-min(T(v,4)+T(16*m+2*z-v,20)+T(8*m+4*z-v,20)+T(9*m-5*z+v,51)for v in range(4*m+1))
def parsecharts(rows):
 r=[]
 for l in rows:
  vals=list(map(int,l.split()));r.append(tuple(sorted(tuple(vals[i:i+6])for i in range(0,len(vals),6))))
 return sorted(r)
def main():
 assert max(L(26,z)for z in range(27))==-11 and max(L(24,z)for z in range(25))==1 and max(L(24,z)for z in range(1,25))==-5
 assert 4*34+min(96-a+a//2 for a in range(13))>225 and 4*39+min(72-a+a//2 for a in range(10))>221
 if len(sys.argv)>2:
  assert len(sys.argv)==6
  pa=Path(sys.argv[5]);assert sha256(pa.read_bytes()).hexdigest()=='fef512cacc9ea3a4e45eaf1e903485084254424fcb2e8e59a04245af1365c9e0'
  del sys.argv[1];old=runpy.run_path(str(pa))
 with TemporaryDirectory()as d:
  g=Path(d)/'gram';b=Path(d)/'bills'
  for e,p in [(g,geo/'gram.cpp'),(b,root/'bills.cpp')]:run(['c++','-std=c++17','-O3',str(p),'-o',str(e)],check=True)
  for t,w,k,ng,n5,n6,h in [(14,33,12,148,1120,742,'a1be2e59616f0214a673fece9be0ca0c92535f2242ca12e41385442587ae81ae'),(15,38,9,127,1220,982,'fdc7c3b1e7dbd1d7e9928232ab1852a1f46644819323f3ad390bd5b466423c6e')]:
   gg=run([str(g),str(t),str(w),'5'],check=True,text=True,capture_output=True).stdout.splitlines();assert len(gg)==ng
   R=[]
   for s in gg:
    u=sorted(embed(s));assert len(u)==t and any(all(sum(x*y for x,y in zip(u[i],u[j]))%7==0 for i,j in combinations(T,2))for T in combinations(range(t),4))
    R.append(' '.join(str(a)for y in u for a in y))
   p=root/f'frame{t}.txt';assert sha256(p.read_bytes()).hexdigest()==h
   orig=p.read_text().splitlines();assert orig[0]==f'{n5+n6} {t}' and len(orig)==1+n5+n6
   if 'old' in locals():assert parsecharts(orig[1:])==sorted(old['frames5'](t,w)+old['run6'](t,w))
   hist=Counter()
   for rows in (R,orig[1:]):
    scores=run([str(b),str(k)],input=f'{len(rows)} {t}\n'+'\n'.join(rows)+'\n',check=True,text=True,capture_output=True)
    for l in scores.stderr.splitlines():
     *key,x=map(int,l.split());hist[tuple(key)]+=x
   assert hist==({}if t==14 else {(220,1,6,2,1,20,1,15,15):4,(220,1,0,8,1,20,0,0,15):1}),hist
   print(t,'groups; all maximum-frame branches',ng,n5,n6,'complete live bills',dict(hist),flush=True)
 for t in range(19):
  z=min(t,19-t,(22-t)//2,(32-t)//4,2 if t>=16 else 99,1 if t==18 else 99)
  for k in range(1+min(t,{14:11,15:9,16:6,17:4,18:1}.get(t,t))):
   m=t+k;K24=(t,k)==(15,9);K21=(t,k)==(17,4);bad=0 if K21 or K24 or(t,k)==(18,1) else z+min(k,z)
   assert k>=2*m-39 and 3*k>=5*m-93 and 4*k+K24>=7*m-131 and 3*k+(K24 or K21)>=5*m-92 and 8*(3*k-5*m+93)>=bad
 assert [a*4158 for a in (39,93,131,92,8*93)]==[162162,386694,544698,382536,3093552]
 print('PASS 26/12 impossible, 24/9 pays one real 024, two real 020s and twenty native 042s; five all-graph transfers.')
if __name__=='__main__':main()
