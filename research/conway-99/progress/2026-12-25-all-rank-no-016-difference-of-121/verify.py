from pathlib import Path
from conditional import *
import json,terminal,verify_base
def check(cols,b,y):
 z=dict(y)
 assert len(z)==len(y) and all(type(j)is int and type(v)is int and 0<=j<len(b)and v!=0 for j,v in y)
 assert sum(b[j]*v for j,v in y)<0
 assert all(sum(z.get(j,0)for j in c)>=0 for c in cols)
def main():
 verify_base.main();D=list(boards());ts=0;nn=0
 for j in(0,1):
  M=model(D[j]);C,B,S,_,_=M;mp={s:i for i,s in enumerate(S)};ids=list(range(len(S)));p=Path(__file__).with_name('pins-%d.json'%j)
  d=json.loads(p.read_text());assert d and d[-1][0]=='complete'
  for key,ps in d[:-1]:
   assert key=='round'and ps;dead=set()
   for s,n,y in ps:
    i=mp[s];assert i in ids and i not in dead;dead.add(i)
    cols,b=pin(M,ids,i);assert len(cols)==n;check(cols,b,y);ts+=n;nn+=1
   ids=[i for i in ids if i not in dead]
  key,num,pr=d[-1];assert num==len(ids);check([C[i]for i in ids],B,pr);ts+=num
  print('core',j,'exact rounds',len(d)-1,'pins',sum(len(v)for k,v in d[:-1]),'remaining columns excluded',num)
 print('PASS: every residual physical 29-site core closed by',nn,'physical 30th-site conditional prices,',ts,'column tests including the two final prices. True 121s on different edges cannot differ by 016.')
 terminal.check()
if __name__=='__main__':main()
