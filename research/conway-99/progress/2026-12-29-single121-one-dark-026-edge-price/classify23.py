import runpy,json,itertools
from collections import Counter
from pathlib import Path
G=runpy.run_path('classify19.py');H0,Bs,fs,opts,pop,R,Z,bits=[G[k]for k in ('H0','Bs','fs','opts','pop','R','Z','bits')]
def ext(tb):
 key,h,t,D,F,mm,yp,yn,fn,fe,ep=tb;cid=key[0];degree=[14-v.bit_count()for v in h];satu=[sum((2-(h[i]>>j&1)-(h[i]&h[j]).bit_count()<=0)<<j for j in range(19)if j!=i)for i in range(19)]
 def add(k,m):
  if any(satu[i]&m or not degree[i]for i in bits(m)):return False
  if any((m&v).bit_count()>2-(m>>i&1)for i,v in enumerate(h)):return False
  if any((m&mm[z]).bit_count()>R[k][z]for z in range(10)):return False
  if any(t[i]!=9 and (h[i]&mm[k]).bit_count()>=R[t[i]][k]for i in bits(m)):return False
  dv=0 if k==7 else 1;fv=1 if k==7 else -1
  if fe[int(fv<0)]+(m&fn[int(fv<0)]).bit_count()>4:return False
  nn=(m&yn).bit_count();pp=(m&yp).bit_count()
  if (dv and nn<2) or nn>(4 if dv else 3)or pp>nn+2-4*dv:return False
  if dv and any((h[i]&yp).bit_count()>=(h[i]&yn).bit_count()+2-4*D[i]for i in bits(m)):return False
  return True
 P=sorted(m for m in opts[cid][7]if (m&4)and add(7,m))
 Ns=[sorted(m|(s<<16)|(1<<18)for m in opts[cid][8]if not(m&4)and add(8,m|(s<<16)|(1<<18)))for s in range(4)]
 wing=mm[3]|mm[4]|mm[5]|mm[6]
 # each named wing has its unique dark neighbor in the known 6-cycle
 occ=0
 for i in bits(wing):
  if (h[i]&(mm[7]|mm[8])).bit_count():occ|=1<<i
 vac=wing&~occ;mask=wing
 for a,b in itertools.combinations_with_replacement(P,2):
  if a&b&mask:continue
  if ((a&b).bit_count()>2):continue
  for s in range(4):
   for c in Ns[s]:
    if ((a&c).bit_count()>1 or (b&c).bit_count()>2):continue
    for d in Ns[3^s]:
     if (b&d).bit_count()>1 or (a&d).bit_count()>2 or(c&d).bit_count()>2:continue
     if ((a|b|c|d)&mask)!=vac or((c&d)&mask):continue
     if a==b and c>d:continue
     ex=[a|(1<<21),b|(1<<22),c|(1<<19),d|(1<<20)];hh=h[:]+ex
     for j,m in enumerate((a,b,c,d),19):
      for i in bits(m):hh[i]|=1<<j
     if any((hh[i]&hh[j]).bit_count()>2-(hh[i]>>j&1)for i in range(23)for j in range(i)):continue
     fmask=[fn[0]|3<<19,fn[1]|3<<21];fees=[sum((hh[i]&u).bit_count()for i in bits(u))//2 for u in fmask]
     if max(fees)>4:continue
     ts=t+[7,7,8,8];DD=D+[0,0,1,1];FF=F+[1,1,-1,-1];ms=[sum((k==z)<<i for i,k in enumerate(ts))for z in range(10)];ypn=yp|3<<21
     if any((hh[i]&ms[z]).bit_count()>R[k][z]for i,k in enumerate(ts)if k!=9 for z in range(10)):continue
     if any((v&ypn).bit_count()>(v&yn).bit_count()+2-4*dd for v,dd in zip(hh,DD)):continue
     yield key+tuple(ex),hh,ts,DD,FF,ms,ypn,yn,fmask,fees,ep
