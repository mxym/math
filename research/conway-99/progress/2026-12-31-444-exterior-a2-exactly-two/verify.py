from pathlib import Path
import subprocess as S,tempfile,itertools as I,sys
d=Path(__file__).absolute().parent
gu=(10,17,96,1,2,4,4)
with tempfile.TemporaryDirectory()as t:
 def exe(n):
  p=Path(t)/n;S.run(['g++','-O2','-std=c++17',d/(n+'.cpp'),'-o',p],check=True);return p
 def run(p,*args,data=None):return S.run([p,*args],input=data,text=True,capture_output=True,check=True)
 cores=run(exe('core'));assert cores.stderr.splitlines()==['2 170 0 0','3 0 0 0']
 boards=sorted(set(tuple(map(int,s.split()[1:])) for s in cores.stdout.splitlines()))
 assert len(boards)==170 and all(len(b)==7 for b in boards)
 cells=run(exe('cells'));assert cells.stderr.splitlines()==['8 192 7','10 480 6'];p=Path(t)/'cells.txt';p.write_text(cells.stdout)
 rows=[]
 for B in boards:
  for o in range(7):
   if gu[o].bit_count()!=1:continue
   for a,b in I.combinations([i for i in range(7) if i!=o and not gu[o]>>i&1],2):
    for pa,pb in I.combinations([v for v in range(8) if B[o]>>v&1],2):
     w=[((B[a]>>v)&1)+((B[b]>>v)&1)for v in(pa,pb)]
     if sorted(w)!=[1,2]:continue
     rows.append([len(rows),8+o,8+a,8+b,*B,*[2 if i in(pa,pb)else 1 for i in range(8)]])
 assert len(rows)==1100
 o=run(exe('groups'),p,data=''.join(' '.join(map(str,v))+'\n' for v in rows))
 a=[list(map(int,s.split()))for s in o.stdout.splitlines()]
 assert len(a)==1100 and [u[0]for u in a]==list(range(1100))
 counts=[sum(x[j] for x in a)for j in (1,2,3)];active=[sum(x[j]>0 for x in a)for j in (1,2,3)]
 assert counts==[13696,11392,0] and active==[164,100,0]
 print('PASS 170 broad cores / 1100 marked leaf roles / 480 labelled group matrices / 6 templates; 13696 -> 11392 -> 0 distinct-mate positive-key capacity, on 164 -> 100 -> 0 roles.')
