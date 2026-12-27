from pathlib import Path
import sys,ast,json
from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
exec((Path(__file__).parent/'local27.py').read_text())
def main(pr):
 tr=ast.parse((Path(sys.argv[1])/'physical.py').read_text());tr.body=[x for x in tr.body if isinstance(x,ast.FunctionDef)and x.name=='p2cases'];assert len(tr.body)==1;exec(compile(tr,'p2cases','exec'),globals())
 cs=list(p2cases());ms=[];seen=set()
 for i in (141,146):
  opt=[a for a in foursets(cs[i])if len(a[0][2])==0 and a[0][0][:2]==a[1][0][:2]]
  for j,bs in enumerate(opt):
   W=motif(cs[i],bs,0,0)
   if W is None:continue
   E,b,L,d,ed=W;from scipy.sparse import eye
   assert len(ed)==61 and E.shape==(36,551) and L.shape==(854,551);L=vstack([L,eye(551,dtype=np.int64,format='csr')]);d=np.r_[d,np.ones(551,np.int64)];M=vstack([E,-L],format='csr');bc=np.r_[b,-d];key=f'{i},{j}';seen.add(key)
   y=np.zeros(len(bc),np.int64)
   for k,a in pr[key]:assert not y[k] and abs(a)<=10;y[k]=a
   assert min(y[len(b):])>=0 and max(y@M)<=0 and y@bc>0;ms.append(int(y@bc))
 assert seen==set(pr)and len(ms)==4;print('PASS all four crossed/cold-local cases: 4 x 551 columns, least margin',min(ms))
if __name__=='__main__':main(json.loads((Path(__file__).parent/'prices.json').read_text()))
