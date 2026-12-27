"""Exact unrooted four-representation 042 obstruction, Zhang, Yongxian.
Python 3, NumPy. No optimizer, learned model, LP or external data is required.
"""
import pathlib,sys
here=pathlib.Path(__file__).resolve().parent
for name in ('core.py','stars.py'):
 exec(compile((here/name).read_text(),str(here/name),'exec'))
NEXPECTED={111:4,130:39,304:2,1384:4,1623:4,1636:4,1642:2,4054:42,4059:50,4647:9}
# Witness station on each physical occupancy orbit; -1 means that unconditioned interval bounds suffice.
CENTERS={111:{0:60},130:{0:57,1:67,2:67,3:66,4:67,5:66,6:67,8:66,9:66,12:66},304:{0:58},1384:{0:55,1:64},1623:{0:55},1636:{0:-1,1:-1},1642:{0:-1},4054:{0:-1,6:-1,22:-1},4059:{0:54,2:-1,16:55},4647:{0:63,1:60}}
NRAW={111:[128],130:[64,80,80,80,80,80,80,80,80,80],304:[4],1384:[52,40],1623:[53],4059:[129,77],4647:[65,80]}
NORBIT={111:[16],130:[4,2,2,2,2,2,2,2,2,2],304:[1],1384:[6,3],1623:[4],4059:[12,41],4647:[17,49]}
def scan():
 pars,mn=orbs(); q={}
 for idx in np.unique(mn):
  st=getinfo(pars[idx])
  if st is None:continue
  A,v,t,X,b=st;l=[];_,n,_,_=ipsearch(X,b,v,solution=l.append)
  if n:q[int(idx)]=n
 assert len(pars)==7776 and len(np.unique(mn))==79 and q==NEXPECTED and sum(q.values())==160
 print('CROWNS',7776,79,q,'attachment tables',sum(q.values()),flush=True)
def window(ids):
 p=list(it.product(range(6),repeat=5));table_count=0;orbit_count=0;range_count=0;root_count=0;star_count=0
 for idx in ids:
  A,v,t,X,b=getinfo(p[idx]);ls=[];ipsearch(X,b,v,solution=ls.append)
  assert len(ls)==NEXPECTED[idx];reps,sig,na=lc_orb(A,v,t,ls);assert reps==list(CENTERS[idx]);table_count+=len(ls);orbit_count+=len(reps)
  raws=[];nors=[]
  for a in reps:
   l=ls[a];i=CENTERS[idx][a]
   if i==-1:
    closed,ph,_=localclose(A,v,t,l);assert closed;root_count+=1;print('closed at bounds',idx,a,ph,flush=True);continue
   assert 54<=i<72;H=Bank(A,v,t,l);raw,_=star_choices(A,v,t,l,i,None);rr=csorbs(A,v,t,l,i,raw)
   raws.append(len(raw));nors.append(len(rr));range_count+=len(raw);star_count+=len(rr);hs=collections.Counter();nm=0
   for k,w in enumerate(rr):
    ans=localclose(A,v,t,l,[(i,w)])
    if ans[0]:hs['bounds']+=1;continue
    feasible,phase,_,nodes=cdomain(H,i,w,True);assert not feasible,(idx,a,i,k)
    hs[phase]+=1;nm+=nodes if type(nodes)==int else 0
   print('closed all stars',idx,a,i,len(raw),len(rr),dict(hs),'dfs nodes',nm,flush=True)
  assert raws==NRAW.get(idx,[]) and nors==NORBIT.get(idx,[])
 print('WINDOW',ids,table_count,orbit_count,root_count,range_count,star_count,'PASS',flush=True)
if __name__=='__main__':
 if len(sys.argv)==1:scan();window(list(NEXPECTED))
 elif sys.argv[1]=='scan':scan()
 else:
  ids=list(map(int,sys.argv[1:]));assert len(set(ids))==len(ids) and all(a in NEXPECTED for a in ids);window(ids)
