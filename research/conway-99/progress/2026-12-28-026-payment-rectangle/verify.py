"""Complete literal rectangle replay; Python >=3.10, standard library only."""
from pathlib import Path
from collections import Counter
from itertools import product
import tempfile,os,shutil,runpy,hashlib,json,base64,zlib
HERE=Path(__file__).resolve().parent
raw=zlib.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(HERE.glob('prices-*.b64'))),validate=True))
assert hashlib.sha256(raw).hexdigest()=='e7642ebfcd7b4f0038d5712d8fc04138cdc4783267ba4c55ffec9fa3a921052c'
P=json.loads(raw);used=set();ccost=Counter();gap={}
def dump(p,data):Path(p).write_text(json.dumps(data,separators=(',',':')))
def price(key,right,cols,ind=False):
 n,g,y=P[key];assert key not in used and n==len(cols)and g>0
 assert all(type(i)is type(v)is int and v and 0<=i<len(right)for i,v in y)and len(y)==len(dict(y))
 assert sum(right[i]*w for i,w in y)==-g
 if ind:
  a=dict(y);assert all(sum(a.get(i,0)for i in col)>=0 for col in cols)
 else:assert all(sum(col[i]*w for i,w in y)>=0 for col in cols)
 used.add(key);ccost[key[0]]+=n;gap[key[0]]=min(g,gap.get(key[0],g))
def main():
 mod=runpy.run_path('rect26.py');G=mod['g'];A=G['A']
 # Check the two private blind vertices per shore in each of the twenty physical native squares.
 C=Counter()
 from itertools import combinations
 for p,q in combinations(range(8),2):
  for b,c in combinations(range(8,16),2):
   s=sum(1<<i for i in (p,q,b,c))
   if any(not(A[i]>>j&1)for i,j in product((p,q),(b,c))):continue
   C[tuple(sum(not(s>>i&1)and not(A[i]&s)for i in range(w,w+8))for w in (0,8))]+=1
 assert C=={(2,2):20}
 cases=list(mod['cases']());dump('rect26_list.json',cases);assert len(cases)==75
 get=runpy.run_path('rect26_price.py')['data'];open16=[]
 for i,c in enumerate(cases):
  v=get(c);key='e'+f'{i:03}'
  if v is None:continue
  if key in P:price(key,*v)
  else:open16.append(i)
 assert len(open16)==21
 gl=runpy.run_path('glue_rect26.py')['some'](cases,lambda v:v in open16);assert len(gl)==326;dump('rect26glue_joint.json',gl)
 make=runpy.run_path('rect26_phys.py')['boards'];Hfolder=Path('rect26H26');Hfolder.mkdir()
 for n,pair in enumerate(gl):dump(Hfolder/f'{n:04}.json',list(make(pair)))
 tab=runpy.run_path('rect26tail.py')['collect'];open26=[];stats=Counter()
 for n,q in enumerate(gl):
  for i,H in enumerate(json.loads((Hfolder/f'{n:04}.json').read_bytes())):
   r,c,zero=tab(n,H);key='h'+f'{n:04}-{i:02}'
   if zero is not None:assert r[zero]>0 and all(col[zero]==0 for col in c);stats['zero']+=1
   elif key in P:price(key,r,c);stats['price']+=1
   else:open26.append((n,i,H));stats['open']+=1
 assert stats=={'zero':172,'price':99,'open':6};print('26-site',stats,flush=True)
 fn=runpy.run_path('rect26mom.py')['data'];rest=[];stats=Counter()
 for n,i,H in open26:
  for a,b in product(range(1,5),range(1,3)):
   v=fn(n,H,a,b);key='m'+f'{n:03}-{i}-{a}-{b}'
   if v is None:stats['empty']+=1
   elif key in P:price(key,*v[:2]);stats['price']+=1
   else:rest.append((n,i,a,b));stats['open']+=1
 assert len(rest)==4;print('joint budgets',stats,flush=True)
 e=runpy.run_path('rect26_eight.py')['eight'];fi=runpy.run_path('rect26finish.py');njoin=n34=0
 for n,i,a,b in rest:
  _,_,_,mm=e(n,i,a,b);njoin+=len(mm)
  for no,m in enumerate(mm):
   for k,(H,ls,F)in enumerate(fi['boards'](n,i,no,m)):
    n34+=1;r,c,zero=fi['common'](n,i,H,ls,F)
    if zero is not None:assert r[zero]>0 and all(zero not in v for v in c);continue
    key='f'+f'{n}-{i}-{a}-{b}-{no}-{k}';price(key,r,c,True)
 assert njoin==50 and n34==10 and set(P)==used and len(used)==207
 print('PASS',len(cases),'local roles',len(gl),'glues',njoin,'eight-site assignments',n34,'full end boards;',len(used),'strict prices',dict(ccost),'columns, gaps',gap,flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  for q in HERE.glob('*.py'):
   if q.name!='verify.py':shutil.copyfile(q,Path(t)/q.name)
  os.chdir(t);main()
