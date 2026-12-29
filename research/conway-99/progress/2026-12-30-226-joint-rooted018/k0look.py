from pathlib import Path
ss=Path('k2look.py').read_text();exec(ss[:ss.index('from collections import defaultdict')]);import json
res=[];tt=Counter()
for b,m in reps:
 for t in range(4,14):
  if b>>(1+t)&1:continue
  w2,w1,w0,wp=s0[t]
  for c in T[t]:
   if c>>3&1:continue
   both=b&c
   if both.bit_count()!=5:continue
   one=b^c;no=U^(b|c)
   P=(wp&no)|(w0&one)|(w1&both);N=(w1&no)|(w2&one)
   if P.bit_count()!=9 or N.bit_count()!=9: continue
   if not short_check(9,P,N):continue
   n3=0
   for v in range(15):
    if (P|N)>>v&1:continue
    h=(adj[v]&P).bit_count()
    if h>3:n3=100;break
    n3+=h==3
   if n3>1:continue
   res.append([str(b),str(c),t,str(P),str(N),m]);tt[(P&NN).bit_count()]+=1
print('k0 s20',len(res),tt,flush=True);Path('k0-20.json').write_text(json.dumps(res,separators=(',',':')))
