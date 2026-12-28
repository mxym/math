"""Exact local complete-domain five-through-016 test. A --sample or --part run is not a complete certificate."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import sys,subprocess,runpy,shutil,tempfile,os,argparse,hashlib
H=Path(__file__).resolve().parent
def build(t,base,grid,CXX):
 for nm,src in [('atlas',base),('wires',base),('canon',base),('screen',base),('active',grid)]:
  subprocess.run([CXX,'-O3','-std=c++17','-I',str(base),str(src/(nm+'.cpp')),'-o',str(t/nm)],check=True)
 for nm in ('solo.hpp','evaluate_weak.cpp'):shutil.copyfile(H/nm,t/nm)
 for nm in ('proj.hpp','xcols.hpp'):shutil.copyfile(grid/nm,t/nm)
 prefix,mark,_=(base/'rights.cpp').read_text().partition('int main(int ac,');assert mark
 (t/'rights.inc').write_text('#undef main\n'+prefix)
 N=runpy.run_path(str(H/'native.py'));runpy.run_path(str(H/'nucleus_audit.py'))['run'](N);S=N['masktab'];out=[]
 for (k,p,n),arr in sorted(N['MM'].items()):
  for a in sorted(arr):
   c=lambda ls:'{'+','.join(map(str,ls))+'}'
   out.append(' {'+str(k)+','+c(p)+','+c(n)+','+c(a)+','+c(S[a])+'},\n')
 (t/'sig.inc').write_text(''.join(out));assert (H/'sig.inc').read_bytes()==(t/'sig.inc').read_bytes()
 for nm,src in [('evaluate','evaluate_weak.cpp')]:subprocess.run([CXX,'-O3','-std=c++17','-I',str(base),str(t/src),'-o',str(t/nm)],check=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=H.parent/'2026-12-28-double121-real-rank-at-least-36')
 p.add_argument('--grid',type=Path,default=H.parent/'2026-12-28-rank38-double121-six-grids');p.add_argument('--jobs',type=int,default=1)
 p.add_argument('--part',default='0/1',help='only positions congruent to i modulo N (i/N); reports PARTIAL unless N=1')
 p.add_argument('--domain-only',action='store_true',help='only validate and print the exact domain, not an exclusion run')
 p.add_argument('--sample',type=int,default=0,help='only run this many leading cases, explicitly not an exclusion run')
 a=p.parse_args();base=a.base.resolve();grid=a.grid.resolve();J=a.jobs;slot,parts=map(int,a.part.split("/"));assert 1<=J<=64 and a.sample>=0 and 0<=slot<parts<=65536
 X=runpy.run_path(str(base/'verify.py'));run,sha=X['run'],X['sha'];filter_panels=runpy.run_path(str(H/'domain.py'))['filter_panels']
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);build(t,base,grid,os.environ.get('CXX','g++'))
  for nm,out,inp,args in [('atlas','a',None,()),('wires','w','a',('save',)),('canon','c','w',('save',)),('screen','s','c',()),('active','r','c',())]:
   if inp:run([t/nm,*args],t/out,t/inp)
   else:run([t/nm,*args],t/out)
  assert sha(t/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567' and sha(t/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
  assert sha(t/'c')=='73bacd5c762b9b1a107242468f741b68195d44573da604754036485c412cd90f' and sha(t/'r')=='7c87dc6f102c1e046bbf4d4e62088979c219ab5080e0757348864db791d6545a'
  n,digest=filter_panels(t/'r',t/'s',t/'eligible',base/'rnk.py')
  assert n==1022407 and digest=='f6a7092453d66c85f38ff03f9c7839b33d9ce20939c4e4eaf5ba132f5caec80b';print('DOMAIN',n,digest,flush=True)
  if a.domain_only:return
  outs=[(t/f'in{j}').open('w')for j in range(J)];nr=(n-1-slot)//parts+1;todo=nr if not a.sample else min(a.sample,nr)
  with (t/'eligible').open()as f:
   for i,l in enumerate(f):
    if i%parts!=slot:continue
    q=i//parts
    if q>=todo:break
    outs[q%J].write(l)
  for z in outs:z.close()
  def job(j):
   inp=t/f'in{j}';out=t/f'out{j}';run([t/'evaluate'],out,inp);c=Counter();hard=0;sparse=[]
   with inp.open()as f,out.open()as g:
    for il,l in enumerate(f):
     s=list(map(int,g.readline().split()));assert len(s)==13 and s[:6]==list(map(int,l.split()));k,op,cut=s[6:9]
     c['all']+=1
     if k>0:sparse.append((il*J+j,' '.join(map(str,s[:9]))+chr(10)))
     if k<0:c['unresolved-rank']+=1
     elif op or cut:c['unresolved-five']+=1
     elif not k:c['no-field']+=1
     else:c['no-five']+=1
     if k>=5:hard+=1;c['at-least-five-single-candidates']+=1
    assert not g.readline()
   print('shard',j,dict(c),'five-or-more single candidates',hard,flush=True);return c,sparse
  C=Counter();sparse=[]
  with ThreadPoolExecutor(max_workers=J)as ex:
   for c,ss in ex.map(job,range(J)):C.update(c);sparse.extend(ss)
  assert C['all']==todo and C['all']==sum(C[x]for x in ('no-field','no-five','unresolved-rank','unresolved-five'))
  if a.sample:print('SAMPLE ONLY',dict(C));return
  assert not(C['unresolved-rank']or C['unresolved-five']),('OPEN CASES',dict(C))
  if parts>1:print('PASS PARTIAL',slot,parts,todo,dict(C));return
  sparse_data=''.join(row for _,row in sorted(sparse)).encode()
  sparse_sha=hashlib.sha256(sparse_data).hexdigest()
  if (H/'manifest.json').is_file():
   import json
   ref=json.loads((H/'manifest.json').read_text());assert sparse_sha==ref['sparse'],('full-run sparse inventory differs',sparse_sha,ref['sparse'])
  print('FULL sparse one-or-more inventory SHA-256',sparse_sha,flush=True)
  print('PASS all',n,'candidate panels individually contain no viable five-way assignment on the stated fourth-entry supports.',dict(C))
if __name__=='__main__':main()
