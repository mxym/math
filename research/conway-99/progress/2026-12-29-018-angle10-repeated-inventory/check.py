from pathlib import Path
from collections import Counter
import json
from rows import rows
p=Path(__file__).resolve().parent
def inputs():
 with open("deckinput_full.txt")as f:
  f.readline();f.readline();assert int(f.readline())==243
  ds=[list(map(int,li.split()))for li in f]
 with open("supports.txt")as f:jj=[tuple(map(int,li.split()))for li in f]
 assert Counter(x[0]for x in jj)=={189:2,191:2,194:2,219:2,242:1} and all(x[1]==0 and len(x)==24 for x in jj) and len(set(jj))==9
 return ds,jj
def proof(row,eq,ub,bds):
 y=[0]*len(bds);rhs=0
 for group,sign,table in [(0,None,eq),(1,-1,ub)]:
  mm=row[group];assert len({i for i,w in mm})==len(mm)
  for i,w in mm:
   assert type(i)==int and 0<=i<len(table) and type(w)==int and (sign is None or w<=0)
   entries,b=table[i];rhs+=w*b
   for j,h in entries:y[j]+=w*h
 upper=sum(max(0,x)*v for x,v in zip(y,bds));return rhs-upper
if __name__=="__main__":
 ds,jj=inputs();pfs=json.loads((p/'dual.json').read_text());assert len(pfs)==9
 for l,row in zip(jj,pfs):
  i,h,S,T,*b=l;eq,ub,bds=rows(ds[i],S,T,b);gap=proof(row,eq,ub,bds)
  assert gap>0;print("deck",i,"edges",len(bds),"nonzero",sum(map(len,row)),"strict gap",gap)
 print("PASS all nine signed double-split configurations excluded.")
