"""Check all saved finite cases, or compare them to an independently regenerated log."""
import json,sys
from pathlib import Path
R={j:json.loads(Path(__file__).with_name('receipt-'+j+'.json').read_text()) for j in ('3490','3741')}
if len(sys.argv)>1:
 seen=set()
 for f in sys.argv[1:]:
  for line in Path(f).read_text().splitlines():
   if not line.startswith('V39FULL '):continue
   _,j,ir,p=line.split(' ',3);i=int(ir)
   assert (j,i)not in seen and json.loads(p)==R[j][i];seen.add((j,i))
 assert seen=={(j,i)for j in R for i in range(16)}
for j,nn,ww in [('3490',752,892183),('3741',747,886382)]:
 count=work=0
 assert len(R[j])==16
 for row in R[j]:
  assert len(row)==1
  g,num,tab=row[0];assert 0<=g<=6 and num==1 and len({tuple(ab)for ab,_,_ in tab})==len(tab)
  for ab,N,ln in tab:
   assert len(ab)==2 and all(0<=v<7 for v in ab) and N>=60
   label,old,cap,n1,n2,vis,over=ln.split();assert label=='V4DONE'
   n1,n2,vis=map(int,[n1,n2,vis]);classes=list(map(int,over.split('/')))
   assert len(classes)==5 and min(classes)>=0 and classes[3:]==[0,0] and n1*n2==vis==sum(classes)
   count+=1;work+=vis
 assert (count,work)==(nn,ww)
 print(j,'of 784 slopes',784-count,'before star;',count,'ordered-cap runs;',work,'pair cases')
