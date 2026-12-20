"""Exact integer checker. E and E*E variables are only bounded 0..1 in this relaxation."""
import struct,json,sys
from itertools import combinations,combinations_with_replacement
from pathlib import Path
def check(G,words,C,c):
 n=len(G);pairs=list(combinations_with_replacement(range(n),2));N=len(pairs)
 ix={p:i+1 for i,p in enumerate(pairs)}
 q={(a,b):14-G[a].bit_count()if a==b else 2-((G[a]>>b)&1)-(G[a]&G[b]).bit_count()for a,b in pairs}
 b=[99-n]+[q[p]for p in pairs];y=dict(c[1]);z=dict(c[2]);assert all(0<=h<=N for h in y)and all(v>=0 for v in z.values())
 needed=sum(v*b[k]for k,v in y.items());ubtotal=0
 for m in words:
  bits=[a for a in range(n)if m>>a&1];v=y.get(0,0)+sum(y.get(ix[p],0)for p in combinations_with_replacement(bits,2))
  ub=1 if len(bits)>=3 else 99-n;ubtotal+=max(0,v)*ub
 edge=[];cost=[];loc={}
 for a,b0 in combinations(range(21,n),2):
  if not q[a,b0]:continue
  if any(((G[a]>>i)&1)and not q[i,b0] or ((G[b0]>>i)&1)and not q[i,a] for i in range(21)):continue
  loc[a,b0]=len(edge);edge.append((a,b0))
  t=y.get(ix[a,a],0)+y.get(ix[b0,b0],0)+y.get(ix[a,b0],0)
  for i in range(21):t+=((G[a]>>i)&1)*y.get(ix[i,b0],0)+((G[b0]>>i)&1)*y.get(ix[i,a],0)
  cost.append(t)
 row=0
 for a,b0 in combinations(range(21,n),2):
  for h in range(21,n):
   i,j=tuple(sorted([a,h])),tuple(sorted([b0,h]))
   if i not in loc or j not in loc:continue
   t=y.get(ix[a,b0],0)
   z1,z2,z3=[z.get(row+d,0)for d in range(3)];row+=3
   cost[loc[i]]+=z1-z3;cost[loc[j]]+=z2-z3;t+=z3-z1-z2;needed-=z3;ubtotal+=max(0,t)
 for h in range(3):
  p=sum(1<<i for i in range(21)if C[i]//2!=h)
  D={i for i in range(n) if not((p>>i)&1)and (G[i]&p).bit_count()==4}
  old=sum((G[a]>>b0)&1 for a,b0 in combinations(D,2));v=z.get(row,0);row+=1;needed-=(3-old)*v
  for j,(a,b0)in enumerate(edge):
   if a in D and b0 in D:cost[j]-=v
 assert all(0<=h<row for h in z)
 gap=needed-ubtotal-sum(map(lambda x:max(0,x),cost));assert gap>0 and gap==c[3],(gap,c[3])
 return gap
def run(ix):
 line=next(v for v in Path('double14-A2forms.tsv').read_text().splitlines()if int(v.split()[0])==ix); C=list(map(int,line.split()[1:22]));raw=[json.loads(v)for v in Path(f'double14-A2Dwide-{ix}.jsonl').read_text().splitlines()]
 table={v[0]:v for v in raw};assert len(table)==len(raw);margins=[];actual=set()
 with open(f'double14-A2Dwide-{ix}.bin','rb')as f:
  while True:
   head=f.read(16)
   if not head:break
   j,k,n,l=struct.unpack('=4i',head);assert k==j and j not in actual;actual.add(j);g=struct.unpack(f'={n}Q',f.read(8*n));w=struct.unpack(f'={l}Q',f.read(8*l))
   if j in table:margins.append(check(g,w,C,table[j]))
 assert set(table)<=actual and all(margins)
 return len(actual),len(margins),min(margins,default=0)
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):print(i,run(i),flush=True)
