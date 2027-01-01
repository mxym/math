"""Universal separated labelled components. All infeasibility rejections have rational/integer certificates."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
from math import lcm
import subprocess,sys
parent=Path(__file__).resolve().parent
first,second=(Path(s).resolve() for s in sys.argv[1:3]);extra=set(sys.argv[3:]);sys.argv=['script',str(first)]
sys.path.insert(0,str(second));from verify import endpoint,inverse,psd
from tables import rk,stages
def run(exe,n,s,cyc,t,pair=0):
 G=stages(n,s);r=rk(G)[0]
 I=next(J for J in combinations(range(n),r) if rk([[G[i][j]for i in J]for j in J])[0]==r)
 det=rk([[G[i][j]for i in I]for j in I])[1];D=[1]*(6-r)
 if det not in (1,2,4):
  if not D:return None
  D[-1]=3
 assert D in ([],[1],[3],[1,1]) # only anisotropic complements reached
 V=inverse(endpoint(n,s,cyc));f=lcm(*(v.denominator for row in V for v in row));q=[[int(x*f)for x in row]for row in V]
 assert f<2*10**9 and max(abs(x)for row in q for x in row)<2*10**9
 data=[n,int(cyc),r,t,pair,*I,*D,*sum(G,[]),f,*sum(q,[])]
 O=subprocess.check_output([exe],input=' '.join(map(str,data)),text=True).strip().split(' | ')
 P=list(map(int,O[0].split()[1:]))if pair else []
 h,v=O[-1].split(' : '); raw,one=map(int,h.split()[-2:]);counts=[[int(k)for k in a.split('/')]for a in v.split()]
 if pair:assert P[-1]==0
 else:assert counts[-1][-1]==0
 return raw,one,counts,P
def main():
 assert extra<={'5c','6c','6c1','7p','6p','5p'}
 with TemporaryDirectory()as td:
  T=Path(td);c=T/'chain';e=T/'block'
  for src,out in ((second/'path.cpp',c),(parent/'blocks.cpp',e)):
   subprocess.run(['c++','-O3','-std=c++17',src,'-o',out],check=True)
  for n,cyc,t,pair in ((5,True,4,0),(6,True,4,0),(6,True,3,1),(7,False,3,0),(6,False,4,0),(5,False,5,0)):
   key=f'{n}'+('c'if cyc else'p')+(str(pair)if pair else'')
   if extra and key not in extra:continue
   L=[v[2:]for v in subprocess.check_output([c,str(n)]+(['c'] if cyc else[]),text=True).splitlines()if v.startswith('M 'if cyc else'W ')]
   A=[s for s in L if psd(endpoint(n,s,cyc))]
   jobs=[]
   for j,s in enumerate(A):
    x=run(e,n,s,cyc,t,pair)
    if x is not None:jobs.append(x)
    print(key,j,s,x,flush=True)
   assert (len(L),len(A),len(jobs))=={(5,True):(1,1,1),(6,True):(1,1,1),(7,False):(257,19,16),(6,False):(60,41,41),(5,False):(9,9,9)}[(n,cyc)]
 print('PARTIAL PASS: '+','.join(sorted(extra)) if extra else 'PASS: no 18 Fano axes with a native coclique; F<=17.')
if __name__=='__main__':main()
