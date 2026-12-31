from pathlib import Path
import json,tempfile,subprocess as sp,sys
exec((Path(__file__).absolute().parent/'form.py').read_text())
d=Path(__file__).absolute().parent
with tempfile.TemporaryDirectory()as t:
 exe=Path(t)/'front';sp.run(['g++','-O2','-std=c++17',d/'front.cpp','-o',exe],check=True)
 result=sp.run([exe],check=True,text=True,capture_output=True);assert result.stderr.splitlines()==['2 170 128 184','3 0 0 0']
 raw=[tuple(map(int,l.split()))for l in result.stdout.splitlines()];assert len(raw)==len(set(raw))==184
 unique={};[unique.setdefault(key(r),r)for r in raw];assert len(unique)==46
 tot=seps=seen=cols=0;umin=None;leaf_intersect=Counter()
 abc='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,-./:;<=>?@[]^_{|}~'
 prices={}
 for u in range(5):
  for n,p in json.loads((d/('prices-%d.json'%u)).read_text()):
   assert n not in prices;prices[n]=p
 for i,r in enumerate(unique.values()):
  data=prices.get(i,[]);Y={j:{k:vs[abc.index(c)]for k,c in enumerate(s) if vs[abc.index(c)]}for j,vs,s in data};assert len(Y)==len(data)
  groups=list(poles(r));tot+=len(groups);assert set(Y)<=set(range(len(groups)))
  for j,(v,w,e)in enumerate(groups):
   if j in Y:
    b,A=rows(r,(v,w,e));assert min(b)>=0
    y=Y[j];assert all(0<=k<len(b) and isinstance(z,int)for k,z in y.items())
    g=sum(b[k]*z for k,z in y.items())-sum(M*max(0,sum(y.get(k,0)for k in a))for M,a in A)
    assert g>0,(i,j,g);cols+=len(A);umin=g if umin is None else min(g,umin);seps+=1
   else:
    x,h=v;z,k=w;assert h==k==2 and e==0 and not(x&z&255) and not((x|z)&(7<<8));c=(x&z).bit_count();assert c in (0,1);leaf_intersect[c]+=1;seen+=1
 assert (tot,seps,seen,leaf_intersect)==(341,280,61,{0:19,1:42})
 pop=Counter()
 for multiplicity,u_degree in ((8,3),(3,2),(4,1),(24,0),(8,2),(16,1),(2,2),(28,1),(6,0)):pop[u_degree]+=multiplicity
 assert pop=={0:30,1:48,2:13,3:8} and sum(pop.values())==99 and sum(i*j for i,j in pop.items())==98
 assert all(2*(m-1)<12 for m in range(1,7)) and 2*7>12
 print('PASS mixed surplus and adjacent surplus both excluded; 46 -> 341 -> 61 (19/42 leaf intersections),',cols,'integer ray checks, minimum gap',umin)
