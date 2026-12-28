"""A single marked 026 two-edge receipt forces exactly one shore wedge. Pure Python."""
import argparse,hashlib,json,os,runpy,shutil,tempfile
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
def audit(base,cores,native):
 with tempfile.TemporaryDirectory()as td:
  w=Path(td);facts=runpy.run_path(str(cores))['generate'](native,w/'cores.hpp');(w/'facts.json').write_text(json.dumps(facts));shutil.copy(base/'classify19.py',w/'classify19.py');os.chdir(w)
  s=runpy.run_path(str(w/'classify19.py'));ext=runpy.run_path(str(base/'classify23.py'))['ext'];bits=s['bits'];seeds=Counter();tot=Counter();sha=hashlib.sha256();seen=set()
  for z in s['tabs']():
   key,h,types,d,f,mm,yp,yn,fn,edges,eD=z
   if not(eD==1 and h[1]&yn and max(edges)<=2):continue
   seeds[key[0]]+=1
   for c in ext(z):
    kk,hh,t,D,F,mask,yp,yn,fn,ed,eD=c
    if max(ed)>2:continue
    assert kk not in seen;seen.add(kk)
    m=[[(i,j)for i in bits(B)for j in bits(hh[i]&B)if i<j]for B in fn]
    assert list(map(len,m))==[2,2]
    p,q,x=0,1,2;assert F[p]==D[p]==1 and F[q]==D[q]==-1 and F[x]==0
    assert all(i==p for i,j in m[0])and all(t[j]==3 for i,j in m[0])
    A,B=m[1];assert A[0]==q and t[A[1]]==6 and (t[B[0]],t[B[1]])==(9,8)and len(set(A+B))==4
    assert [j for j in A+B if hh[p]>>j&1]==[q]
    leaves=[j for i,j in m[0]];lo=list(bits(hh[leaves[0]]&hh[leaves[1]]));assert len(lo)==2 and p in lo
    opp=next(j for j in lo if j!=p);assert opp<16 and F[opp]==-1 and d[opp]in (-1,0) and facts[2][kk[0]][opp]==1 and all(facts[2][kk[0]][j]==-1 for j in leaves)
    sha.update((json.dumps([kk,m,opp],separators=(',',':'))+'\n').encode());tot[kk[0]]+=1
  assert seeds=={0:8,2:13,5:4,7:4}and tot=={0:91,2:504,5:103,7:103}
  print('19-site domain per signed old chart',dict(sorted(seeds.items())),'total',sum(seeds.values()))
  print('23-site domain per signed old chart',dict(sorted(tot.items())),'total',sum(tot.values()),'manifest',sha.hexdigest())
  print('PASS two positive edges are the p-centered path; negative edges are two disjoint edges; p sees only q among the four negative nonisolates; its second leaf-common neighbor lies on the original ordinary core.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,default=P.parent/'2026-12-29-single121-one-dark-026-edge-price');a.add_argument('--cores',type=Path,default=P.parent/'2026-12-28-single121-one-dark-125-receipt-cap'/'cores.py');a.add_argument('--native',type=Path,default=P.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');w=a.parse_args();audit(w.base.resolve(),w.cores.resolve(),w.native.resolve())
