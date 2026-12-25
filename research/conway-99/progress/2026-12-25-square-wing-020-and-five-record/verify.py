"""Regenerate every mother, every exterior column and every integer price."""
from pathlib import Path
from subprocess import check_output,run
from itertools import combinations
from math import comb
from tempfile import TemporaryDirectory
import json,os
H=Path(__file__).resolve().parent
def exc(path,*args,inp=None):
 return check_output([str(path),*map(str,args)],input=inp)
def replay(ext,price):
 k=24;pairs=list(combinations(range(k),2));index={e:i for i,e in enumerate(pairs)}
 u=list(map(int,ext.split()));n=u[0];c=u[1:25];C=u[25:]
 assert n==len(C)>0 and len(set(C))==n
 b=[75]+[14-x.bit_count()for x in c]+[2-(c[i]>>j&1)-(c[i]&c[j]).bit_count()for i,j in pairs]
 assert min(b)>=0 and sorted(price)==price and all(type(i)==type(v)==int and 0<=i<len(b) and v for i,v in price)
 y=dict(price);assert len(y)==len(price) and sum(v*b[i]for i,v in price)<0
 for m in C:
  g=[i for i in range(k)if m>>i&1]
  z=y.get(0,0)+sum(y.get(1+i,0)for i in g)+sum(y.get(25+index[i,j],0)for i,j in combinations(g,2))
  assert z>=0
 return n
def main():
 with TemporaryDirectory() as d:
  d=Path(d)
  for z in ('scan','canon','exts'):
   run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(H/(z+'.cpp')),'-o',str(d/z)],check=True)
  for l,v,n,orbs,expec in [('A',0,304,76,27963),('B',1,13980,1131,396460)]:
   raw=exc(d/'scan',v,9223372036854775807,'print');assert len(raw.splitlines())==n
   canon=exc(d/'canon',v,inp=raw);assert len(canon.splitlines())==orbs
   ex=exc(d/'exts',v,inp=canon).splitlines();pr=sum((json.loads(x.read_text())for x in sorted(H.glob('prices_'+l+'*.json'))),[])
   assert len(pr)==len(ex)==orbs
   V=sum(replay(a,b)for a,b in zip(ex,pr));assert V==expec
   print('PASS',l,n,'row representatives,',orbs,'kernel orbits,',V,'external columns',flush=True)
 def R(m):
  q,s=divmod(4*m,10);return 2*(4*m*m-(10-s)*q*q-s*(q+1)**2)
 assert R(8)==304<11*comb(8,2) and R(7)==232==11*comb(7,2)+1
 assert 4**2%7!=0 and (4**2-1)%7!=0
 assert R(4)==72 and R(5)==120
 L=[frozenset(p)for p in combinations(range(5),2)]
 for h,ell in [(3,1),(4,4)]:
  B={}
  for t in combinations(L,h):
   k=tuple(sum(i in p for p in t)for i in range(5));B.setdefault(k,[]).append(frozenset(t))
  assert min(len(a&b)for cls in B.values()for a in cls for b in cls if all(x&y for x in a for y in b))==ell
 print('PASS no signed-unit 020 contained in exclusive wings of an induced physical C4. u_T<=4 all ranks, <=3 without true 022, by five-record packing.')
if __name__=='__main__':main()
