"""Integer enumeration: from the pin signs to labelled cycles and simultaneous finite embeddings."""
import subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product,combinations
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from tables import stages,states,rk
def local():
 bit=lambda x,y:(x&y).bit_count()%2
 A=range(1,8)
 squares=[]
 for a,b in combinations(A,2):
  c,d=[q for q in A if bit(a,q) and bit(b,q)]
  squares.append(({a,b},{c,d},a^b,c^d))
 tot=0
 for p,q in product(A,repeat=2):
  if bit(p,q):continue
  for g,h in product(squares,repeat=2):
   gu,gv,gb,gd=g;hu,hv,hb,hd=h
   if p not in gu or q not in hv or q in gv or p in hu or q==gd or p==hb:continue
   # both arms' physical overlapping squares cannot have a common edge
   if (gu&hu) and (gv&hv):continue
   assert not(gu&hu) and not(gv&hv)
   assert gb in hu and hd in gv
   tot+=1
 assert tot>0
 return tot
def main():
 print('labelled local arm triples',local())
 with TemporaryDirectory()as td:
  t=Path(td);exe=t/'cycles';bl=t/'block'
  for src,out in [('cycles',exe),('block',bl)]:
   subprocess.run(['c++','-O3','-std=c++17',P/(src+'.cpp'),'-o',out],check=True)
  def lines(*args):return subprocess.check_output([exe,*map(str,args)],text=True).splitlines()
  assert lines(11)[-1]=='11 0 0'
  C={n:[s[2:]for s in lines(n,'c')if s.startswith('M ')]for n in range(5,12)}
  assert [len(x)for x in C.values()]==[1,1,0,4,0,0,0]
  # A cycle of length 12 has its own wrap-around restrictions on external strong neighbours,
  # but its 11 consecutive vertices still satisfy the ordinary-path necessary conditions.
  print('cycle counts',{n:len(x)for n,x in C.items()})
  total=before=after=0
  for n,SS in C.items():
   for ii,s in enumerate(SS):
    rows,R=states(n,s);print('anchor',n,ii,rows,len(R),flush=True)
    assert (rows,len(R))=={5:(2214,22272),6:(316,22752),8:(688,14456)}[n]
    f=t/'points'
    with f.open('w')as o:
     print(len(R),file=o)
     for r in R:print(*r,file=o)
    for m,TT in C.items():
     for j,v in enumerate(TT):
      # Symmetry of the existence question: it suffices to pick each UNORDERED pair once.
      if (n,ii)>(m,j):continue
      with f.open()as fin:
       out=subprocess.check_output([bl,v,str(m),str(n)],stdin=fin,text=True).strip()
      a,b=out.split(' | ');nn=int(a.split()[-1]);cc=int(b)
      assert nn==cc==(10 if n==m==5 else 0),(n,m,ii,j,out)
      total+=1;before+=nn;after+=nn-cc
  assert (total,before,after)==(21,10,0)
 print('PASS 11-path zero; cycles 1,1,4; 21 template pairs, 10 labelled double pentagons all strong C4; F<=20')
if __name__=='__main__':main()
