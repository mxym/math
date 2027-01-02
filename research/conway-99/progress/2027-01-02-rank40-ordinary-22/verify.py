from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess,sys,json
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p))
from charts import hosts,domain,tip,tips,edges,kind
def run():
 S=sorted(hosts());assert len(S)==4
 packs=[];card=[]
 for shape,m in S:
  v=domain(m);card.append(len(v));packs.append(str(len(v)))
  for mask,s in v:packs.append(' '.join(map(str,(mask,*s))))
 assert card==[1096,1081,1096,1111]
 inp=('\n'.join(packs)+'\n').encode();T=[None]*11
 expected={8:[(0,0)]*4,7:[(2476,1296),(64,0),(1294,648),(160,0)],6:[(149584,132304),(121304,107192),(128768,114016),(100040,88568)]}
 with TemporaryDirectory()as tmp:
  e=Path(tmp)/'pencil';subprocess.run(['g++','-std=c++17','-O3',str(p/'pencil.cpp'),'-o',str(e)],check=True)
  for k in (8,7,6):
   res=subprocess.check_output([e,str(k)],input=inp).decode().splitlines();cnt=[];ids=[];q=set()
   for l in res:
    tag,*r=l.split();a=list(map(int,r))
    if tag=='R':
     n,y,c1,c2,c3,c4,remote,count=a;assert n==k+3 and count>0 and remote>=8*n-72;q.add((y,c1,c2,c3,c4))
    elif tag=='F':cnt.append(tuple(a))
    else:
     assert tag=='HOST' and a[:4]==[len(ids),card[len(ids)],0,0];ids.append(a[0])
   assert cnt==expected[k] and len(ids)==4
   if k<8:T[k+3]=q
   else:assert not q
   print('PASS',k+3,'edge occupants:',cnt,'tip profiles:',len(q),flush=True)
 assert T[10]=={(0,3,0,9,0),(1,2,0,9,0)}and len(T[9])==11
 return T
def price(T,writing=False):
 for k,limit in ((12,70),(13,74),(14,76)):
  rows=tip(k,T);ty={kind(t,y,d)for t,y,d,c in rows}
  A=list(tips(rows))+list(edges(ty))
  # Include all balances, with 5-occupant positions retained as a relaxation
  keys=sorted({'k','t','y'}|{j for r in A for j in r if isinstance(j,tuple)},key=str)
  bc={'k':k,'t':92,'y':46}
  if writing:
   import numpy as np
   from scipy.optimize import linprog
   q=10**6
   B=np.array([[r.get(j,0)for r in A]for j in keys])
   res=linprog([r.get('d',0)for r in A],A_eq=B,b_eq=[bc.get(j,0)for j in keys],A_ub=[[r.get('sing',0)for r in A]],b_ub=[0],bounds=(0,None),method='highs')
   assert res.success
   vals={str(j):round(q*x)for j,x in zip(keys,res.eqlin.marginals)if round(q*x)}
   vals['sing']=round(q*res.ineqlin.marginals[0]);obj=dict(scale=q,w=vals)
   (p/('price-%d.json'%k)).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n')
  vals=json.loads((p/('price-%d.json'%k)).read_text());Q=vals['scale'];w=vals['w']
  assert type(Q)is int and Q>0 and set(w)<={str(j)for j in keys}|{'sing'} and all(type(v)is int for v in w.values())and w.get('sing',0)<=0
  def v(r):return sum(w.get(str(j),0)*x for j,x in r.items())
  eps=max(0,max(v(r)-Q*r.get('d',0) for r in A))
  # There are k tip columns and at most 38 full-edge columns on any candidate star.
  lower=v(bc)-(k+38)*eps;assert lower>Q*limit,(k,lower,Q,limit)
  print('PASS k',k,'tip profiles',len(rows),'full-edge rows',len(A)-len(rows),'certified degree sum >=',lower,'/',Q,'>',limit,flush=True)
if __name__=='__main__':
 if not __debug__:raise ValueError('assertions required')
 price(run(),len(sys.argv)==2 and sys.argv[1]=='--develop')
