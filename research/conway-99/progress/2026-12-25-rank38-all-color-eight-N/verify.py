"""Arguments: original short-circle/verify.py, full-fiber-price/verify.py, broad-component directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations,combinations_with_replacement
from importlib.util import spec_from_file_location,module_from_spec
from subprocess import run
import sys
sp=spec_from_file_location('wholeanchors',Path(__file__).with_name('anchors.py'))
ac=module_from_spec(sp);sp.loader.exec_module(ac)
def weight(L):return sum(ac.w(x,y)for j,x in enumerate(L)for y in L[:j])
def main():
 # Direct all-rank38 Q_25>=13 without any spectral/marker hypothesis beyond the six-space.
 fr=ac.fr;P=fr.pr
 assert P.L(25)==-8 and P.Tu(25,3)==92 and [P.anchor(25,k)for k in (4,5,6)]==[83,75,78]
 assert not list(fr.fb.cases(25,76));assert -8+7*12==76
 with TemporaryDirectory()as td:
  exe=Path(td)/'faces';run(['c++','-O3','-std=c++17',str(Path(__file__).with_name('faces.cpp')),'-o',str(exe)],check=True)
  def face(m,C,k,cap,rads):
   small=[row for row in C if 4*weight(row)<=cap];md=cap//4
   data=f'16 {m} {k} {cap} {md} {P.L(m)} {len(small)} {sum(1<<r for r in rads)}\n'+'\n'.join(' '.join(str(a)for x in row for a in x)for row in small)+'\n'
   lines=run([str(exe)],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
   tab={tuple(int(y)for y in x[1:-1]):int(x[-1]) for x in map(str.split,lines) if x[0]=='price'}
   print('groups',m,'axes',k,rads,'budget',cap,'charts',len(small),'prices',tab,lines[-1],flush=True)
   return tab
  C=ac.charts(16,37);assert len(C)==80
  assert not face(16,C,2,149,[7])
  assert face(16,C,3,142,[8,9])=={(8,9,9):142,(8,8,9):140,(8,8,8):142}
  assert (8,10)not in face(16,C,2,124,[8,10])
  assert not face(16,C,3,122,[10,11])
  D=ac.charts(15,33);assert len(D)==122
  assert not face(15,D,2,135,[7])
 # All possible multisets of actual radii in sixteen groups. A radius 12..18
 # contributes one unit of early-Q exactly as a placeholder 12. All internal
 # radii are short, since a split into two long groups leaves 17 groups/8 toggles.
 for rs in combinations_with_replacement(range(7,13),9):
  n=sum(r<=11 for r in rs)
  if 9+n<13:continue
  v=112
  for r in rs:
   if r<=9:v=max(v,{7:136,8:124,9:126}[r])
  for rr in combinations(rs,2):
   if rr==(7,7):v=max(v,150)
   if rr[0]==7 and rr[1]in(8,9):v=max(v,143)
   if rr in [(8,8),(8,9),(9,9)]:v=max(v,{(8,8):134,(8,9):133,(9,9):135}[rr])
   if rr==(8,10):v=max(v,125)
  for rr in combinations(rs,3):
   if all(x in(8,9)for x in rr):v=max(v,{(8,8,8):142,(8,8,9):140,(8,9,9):142,(9,9,9):143}[rr])
   if all(x in(10,11)for x in rr):v=max(v,123)
  assert v+sum(rs)>212,rs
 assert 136+13*7>226
 eq=[[] for _ in range(5)]
 for t in range(19):
  for k in range(min(t,{18:1,17:4,16:8,15:12}.get(t,t))+1):
   z=8*k-11*(t+k)+201;assert z>=0
   if z<5:eq[z].append((t,k))
 assert eq==[[(15,12),(18,1)],[(16,8)],[(17,4)],[(15,11),(18,0)],[(16,7)]]
 assert 201*4158==835758
 print('PASS all rank38: 15/16/17/18 mutually long groups have at most 12/8/4/1 switches. No original-Fano correction: 8N>=11B-835758. Equality only m19/m27 physical matchings.')
if __name__=='__main__':main()
