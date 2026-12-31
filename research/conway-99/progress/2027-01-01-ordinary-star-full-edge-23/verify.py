from pathlib import Path
import json,runpy
p=Path(__file__).resolve().parent
make=runpy.run_path(str(p/'core.py'))['population']
for s,goal in [(34,9124),(35,138)]:
 cols,labels,rhs,ine=make(12,5,23,s)
 assert not ine
 rows=json.loads((p/f's{s}.json').read_text());assert len(rows)==1
 ct,record,price=rows[0];assert ct==[] and record==goal
 w=[0]*len(rhs)
 for i,a in price:
  assert w[i]==0 and a;w[i]=a
 Q=1000000
 eps=max(0,max(sum(w[i]*a for i,a in col)-Q*cost for col,cost in cols))
 v=sum(a*b for a,b in zip(w,rhs))-eps*78
 low=-((-v)//Q)
 assert low==goal
 print('k12 j5 m23 s',s,'columns',len(cols),'integer packed rows',len(price),'eps',eps,'numerator',v,'denominator',Q,'P >=',low)
assert 23*22//2<9124
print('PASS: s=34 excluded, s=35 implies P>=138.')
