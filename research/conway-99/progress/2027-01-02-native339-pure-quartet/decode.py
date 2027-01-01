"""Recover both genuine parents from an unordered same-side pair and its two physical hubs."""
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import corebanks,X,Y,Z,E
def main():
 # Order the hubs by product with the sides (18 then 4), order the side fields arbitrarily.
 # Pool the choices before calculating any colors. No board identifier is included in a color.
 variants=((X,Y,Z[0],Z[4]),(X,Y,Z[4],Z[0]),(Y,X,Z[1],Z[3]),(Y,X,Z[3],Z[1]))
 data=[]
 for idx,g,M,b,A,n,F,sg in corebanks():
  for v in variants:
   colors=list(zip(*(F[c][0]+F[c][1] for c in v)))
   label=list(map(tuple,sg))+[E.C(m&63) for m in M]
   data.append((list(g)+M,colors,label))
 C=[v[1]for v in data];hist=[]
 while True:
  outside={t for c in C for t in c[18:]};old=len({t for c in C for t in c});new=[]
  for (adj,_,_),colors in zip(data,C):
   masks={}
   for j,col in enumerate(colors[:18]):
    if col not in outside:masks[col]=masks.get(col,0)|(1<<j)
   # Absent old-color coordinates have count zero at every physical station of this candidate.
   new.append([(col,tuple(sorted((p,d)for p,m in masks.items()if(d:=(v&m).bit_count()))))for col,v in zip(colors,adj)])
  palette={s for c in new for s in c};code={s:i for i,s in enumerate(sorted(palette))}
  C=[[code[t] for t in c] for c in new];hist.append((old,len(palette)))
  if len(palette)==old:break
  assert len(palette)>old
 targets=defaultdict(set)
 for (_,_,labels),colors in zip(data,C):
  for t,s in zip(colors,labels):targets[t].add(s)
 assert set.union(*targets.values())=={(0,0),(1,0),(0,1),(-1,-1),(-1,0),(0,-1)}
 assert all(len(v)==1 for v in targets.values())
 print('same-side joined physical domains',len(data),'station-role occurrences',sum(len(a)for a,_,_ in data),'canonical refinement steps',hist,'ambiguous ordered-parent labels',0)
if __name__=='__main__':main()

