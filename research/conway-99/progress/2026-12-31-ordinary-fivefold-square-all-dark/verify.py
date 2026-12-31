from itertools import combinations,permutations,product
from collections import Counter
rows0=[43,86,89,101,149,172,178,202]
def edge(a,b):return (rows0[max(a,b)-8]>>(min(a,b))&1) if min(a,b)<8<=max(a,b) else 0
def lex(A):return tuple(sum(edge(x,y)<<j for j,y in enumerate(A)) for x in A)
def types():
 out={}
 for a,c in permutations(range(8),2):
  common=[j for j in range(8,16) if edge(a,j) and edge(c,j)]
  if len(common)!=2:continue
  for b,d in permutations(common):
   S=[a,b,c,d];B=[t for t in range(16)if t not in S and not any(edge(x,t)for x in S)]
   W=[[t for t in range(16)if t not in S and edge(i,t)]for i in S]
   for p,q in permutations(B[:2]):
    for r,s in permutations(B[2:]):
     # dark order prev+ (field -), prev- (field +), next+ (field +), next− (field −)
     key=min(lex(S+[r,p,q,s]+list(sum(L,()))) for L in product(*(permutations(v) for v in W)))
     out[key]=1
 return sorted(out)
def adj(m,i,j):return (m[i]>>j)&1
def trans(m,P,Q): # new core names S -> old per P, dark -> old per Q, wing re-order freely
 oldW=lambda j:(8+2*j,9+2*j)
 def lex2(names):return tuple(sum(adj(m,x,y)<<j for j,y in enumerate(names)) for x in names)
 return min(lex2(list(P)+[4+t for t in Q]+list(sum(L,()))) for L in product(*(permutations(oldW(k)) for k in P)))
def maplocal(i):return list(range(4))+[4+2*((i-1)%5)+j for j in (0,1)]+[4+2*i+j for j in(0,1)]+[14+8*i+j for j in range(8)]
def makeinputs():
 ts=types();D={v:i for i,v in enumerate(ts)}
 with open('types.txt','w')as fp:
  for m in ts: print(*m,file=fp)
 # allowed D4 on S and C5 inversion and global sign on all labels. Rotate S by y so sign fixed if even; odd -> swap signs also each far index local coefficient
 transs=[]
 for y,sy,sz in product(range(4),(1,-1),(1,-1)):
  P=[(y+sy*j)%4 for j in range(4)]
  # z orientation reversal swaps incoming and outgoing dark dim and negates their sign once, S sign switch also negates.
  ch=(y%2)^(sz<0); Q0=[((2 if sz<0 else 0)+j^ch) for j in (0,1)]+[((0 if sz<0 else 2)+j^ch) for j in(0,1)]
  T=[D[trans(m,P,Q0)]for m in ts]
  transs.append((sz,T))
 with open('syms.txt','w')as fp:
  for sz,T in transs:print(sz,*T,file=fp)
 
from hashlib import sha256
from pathlib import Path
import tempfile,subprocess,os,sys
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def main():
 if not __debug__:raise ValueError('enable assertions')
 root=Path(__file__).resolve().parent
 assert len(sys.argv)<=2
 tmp=tempfile.TemporaryDirectory() if len(sys.argv)==1 else None
 work=Path(tmp.name if tmp else sys.argv[1]).resolve();work.mkdir(parents=True,exist_ok=True);os.chdir(work)
 makeinputs()
 assert sha('types.txt')=='f4242815ec792f911bfe7917d60f27d487a74ea0f0ef81237bc929b60bc4640d'
 assert sha('syms.txt')=='fb9a4127cd1981b3747c4f46f82e71f5b284dff98e7924619ce25914ac678029'
 subprocess.run(['g++','-O3','-std=c++17',str(root/'pencil.cpp'),'-o','pencil'],check=True)
 for stage,fi,fo,tail,hexhash in [
 ('front',os.devnull,'front.txt','front 4882432 62236 62236 2107','055b7a44549b666a96fd796cca80bac0d39b982071be80b4c4b6d3d98b0a32d2'),
 ('rows','front.txt','rows.txt','rows 2107 589 0','77133ddf3d072a20f54359026ba3e1928cf766603fb0b1aed7f4a257f27eba77'),
 ('pairs','rows.txt','terminal.txt','pairs 589 180 0 1558 0 0 0','e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')]:
  with open(fi)as a,open(fo,'w')as b:r=subprocess.run(['./pencil',stage],stdin=a,stdout=b,stderr=subprocess.PIPE,check=True,text=True)
  print(r.stderr.strip(),flush=True);assert r.stderr.strip()==tail and sha(fo)==hexhash
 print('PASS: no light pentagon; every fivefold ordinary square is entirely at four.')
if __name__=='__main__':main()

