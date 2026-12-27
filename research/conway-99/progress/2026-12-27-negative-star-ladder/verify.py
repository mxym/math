from pathlib import Path
import sys,json
def run(base,up):
 native={};exec((base/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],native)
 raw=(up/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0]
 assert raw.count('max(0,54-n+k)')==2 and raw.count('for e in range(n*(27+n)//18+1):')==1
 raw=raw.replace('max(0,54-n+k)','(max(0,54-n+k)+1)').replace('for e in range(n*(27+n)//18+1):','for e in ewindow:')
 d={};exec(raw,d)
 yy={tuple(map(int,key.split(','))):w for key,w in json.loads((Path(__file__).parent/'prices.json').read_text()).items()}
 seen=set()
 for n,k,e0,count,expected,m0 in [(37,6,109,19,2238,14),(39,7,123,15,1760,3),(41,8,135,6,647,3)]:
  assert native['edgeCap'](n,-1)==e0;caps={}
  for e,M,T in native['admissible'](n,k):caps[e]=max(T,caps.get(e,-1))
  lim={}
  for T in range(7,max(caps.values())+1):
   d['ewindow']=[e for e in caps if e<=e0 and T<=caps[e]]
   ms={}
   for e,M,c,z in d['both'](n,k,T,32):
    if d['walkcut'](n,k,e,T,M,c):ms.setdefault(e,set()).add(M)
   for e,Q in ms.items():lim[e,T]=min(Q),max(Q)
  cells=0;cost=[]
  assert len(lim)==count
  for (e,T),(lo,hi) in sorted(lim.items()):
   seen.add((n,e,T));y=yy[n,e,T]
   M,b,ne=native['sysN'](n,e,T,-1,lo,hi)
   assert len(M)==len(y) and all(type(i)is int for i in y)and min(y[ne:])>=0
   assert max(sum(i*z for i,z in zip(y,col))for col in zip(*M))<=0
   cost.append(sum(i*z for i,z in zip(y,b)));cells+=len(M[0])
  assert cells==expected and min(cost)==m0>0
  print('PASS negative closed star',n,k,len(lim),cells,min(cost),flush=True)
 assert seen==set(yy) and len(seen)==40
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
