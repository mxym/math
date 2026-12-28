"""Regenerate the complete eligible panel list after the published low-rank eliminations."""
import hashlib,runpy
from collections import Counter
from pathlib import Path
def filter_panels(factive,fsingular,output,rank_source):
 inertia=runpy.run_path(str(rank_source))['inertia'];drop=set();counts=Counter()
 with Path(fsingular).open()as f:
  for l in f:
   t=list(map(int,l.split()));assert len(t)==70
   m=[t[6+i:6+i+8]for i in range(0,64,8)];assert m==list(map(list,zip(*m)))
   r=inertia(m);counts[r]+=1
   if r<8:k=tuple(t[:6]);assert k not in drop;drop.add(k)
 assert {r:n for r,n in counts.items()if r<8}=={-1:1227,4:1,5:22,6:708,7:6179}
 h=hashlib.sha256();n=0;nr=0
 with Path(factive).open('rb')as f,Path(output).open('wb')as o:
  for l in f:
   nr+=1
   if tuple(map(int,l.split()))in drop:drop.remove(tuple(map(int,l.split())));continue
   h.update(l);n+=1;o.write(l)
 assert not drop and nr==1030544 and n==1022407
 return n,h.hexdigest()
