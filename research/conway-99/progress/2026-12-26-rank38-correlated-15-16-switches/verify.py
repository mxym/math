"""Replay exact mother/antipodal bills, radius regimes and 4158-root tariffs."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from itertools import combinations_with_replacement
import sys
assert __debug__
base=Path(__file__).resolve().parent
raw={m:(base/f'charts{m}.txt').read_bytes()for m in (15,16)}
assert [sha256(raw[m]).hexdigest()for m in (15,16)]==['1eecc8ea1221e2b8f6b14622a43d07162e5db1810d87a637a2b3a24d317e9227','08a5022bcb5471a69a8233861e640edd9cb1ec6b87ee20bdab86f3a76fa27fdf']
def parse(s):
 lines=s.decode().splitlines();n,m=map(int,lines[0].split());out=[]
 for ln in lines[1:]:
  row=list(map(int,ln.split()));assert len(row)==6*m;out.append(tuple(sorted(tuple(row[i:i+6])for i in range(0,len(row),6))))
 assert len(out)==n
 return sorted(out)
if len(sys.argv)>1:
 # Same argv[1:4] convention as the frozen frame helper.
 assert len(sys.argv)==5
 from importlib.util import spec_from_file_location,module_from_spec
 p=Path(sys.argv[4]); assert sha256(p.read_bytes()).hexdigest()=='fef512cacc9ea3a4e45eaf1e903485084254424fcb2e8e59a04245af1365c9e0'
 sp=spec_from_file_location('ac_rebuild',p);ac=module_from_spec(sp);sp.loader.exec_module(ac)
 for m,lim in [(15,33),(16,37)]:assert parse(raw[m])==sorted(ac.charts(m,lim))
def high(m,k,bound):
 K,V={15:(34,226),16:(38,212)}[m]
 # A high corner implies sum radii + matching benefit <= V-4K.
 # First use only Fano-Fano matches with nonzero product; bound all other r by >=8.
 H=V-4*K
 cases=[]
 for a in range(k+1):
  for extra in range(H+1):
   s=7*a+8*(k-a)+extra
   if (a==k and extra)or s+a//2>H:continue
   cases.append((a,extra,s,a//2))
 assert cases==bound
 for a,e,s,paid in cases:
  # One actual Fano angle at least 2, or a switchable negative triple in the
  # sign matrix: either strictly increases the guaranteed matched saving.
  assert s+2+(a-2)//2>H and s+3+(a-3)//2>H
  assert a-int(a%7==1)>6 # finite rank of J-I
def main():
 high(15,12,[(11,0,85,5),(12,0,84,6)])
 high(16,8,[(7,0,57,3),(8,0,56,4)])
 for a in [0,1]:
  # At a minimum 34, all non-Fano lengths are <=11: no isotropic/norm-zero exception.
  s=7*a+8*(11-a);assert 136+s+4>226
  assert 136+s+3>226 or (a==1 and 136+s+3==226)
 assert 8-1==7>6 and all(x%7 for x in (16,2*16-2,2*16+2))
 with TemporaryDirectory()as td:
  exe=Path(td)/'bills';run(['c++','-std=c++17','-O3',str(base/'verify.cpp'),'-o',str(exe)],check=True)
  for m,k,want in [(15,12,['ALL 15 12 122 240 0']),(15,11,['ALL 15 11 122 230 0']),(16,8,['43 28 low 208 nodes 690344 leaf 13752 pass 0 minv 228','ALL 16 8 80 208 1'])]:
   o=run([str(exe),str(k)],input=raw[m],capture_output=True,check=True).stdout.decode().splitlines();assert o==want,(m,k,o);print(*o,sep='\n',flush=True)
 # Every vertex restored after matching peeling adds at least two short pairs.
 for t in range(19):
  for k in range(1+min(t,{15:11,16:7,17:4,18:1}.get(t,t))):
   m=t+k; z=int((t,k)==(15,11)); x=int((t,k)==(18,1))
   assert 7*k>=10*m-183
   assert 9*k+z>=13*m-238
   assert 7*k+x+z>=10*m-182
 assert [183*4158,238*4158,182*4158]==[760914,989604,756756]
 for B,lo in [(91122,21665),(96443,29351),(97054,30234)]:assert (13*B-989604+8)//9==lo
 print('PASS rank 38: 15/16 cross-long groups have at most 11/7 switches. Eleven at 15 needs two different genuine Fano lines. Graphwide costs and fourth-entry endpoint bills verified.')
if __name__=='__main__':main()
