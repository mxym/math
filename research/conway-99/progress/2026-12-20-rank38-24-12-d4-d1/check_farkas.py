"""Pure-Python exact verification of the three Farkas gaps. Requires only the
physical input emitted by run.py and the integer meta file generated previously.
No floating arithmetic, LP solver, or candidate six-row dumps are used here."""
import itertools as I,json,sys
from collections import Counter,defaultdict
from pathlib import Path
D=Path(__file__).resolve().parent

def certificate(old,met,rec,f2):
 t=list(map(int,Path(old).read_text().split())); assert t[0]==4
 A=[t[1+24*i:25+24*i]for i in range(24)];B=[t[577+12*i:589+12*i]for i in range(12)];H=[t[721+24*i:745+24*i]for i in range(4)];g=t[817:829]
 lin=lambda f:[sum((f//7**k%7)*H[k][j]for k in range(4))%7 for j in range(24)];u=lin(463);v=lin(f2)
 t=iter(map(int,Path(met).read_text().split()));assert next(t)==30;Z=[tuple(next(t)for _ in range(4))for k in range(30)];slot={x:k for k,x in enumerate(Z)}
 while (f:=next(t))>=0:
  i,n,m=[next(t)for _ in range(3)];words=[next(t)for _ in range(n)];required=[next(t)for _ in range(m)];p=[next(t)for _ in range(30)];bank=[[[next(t)for _ in range(10)]for j in range(next(t))]for c in range(27)]
  if f==463 and i==0:break
 else:raise ValueError('missing pure profile')
 col=[i//8 if i<24 else (i-24)//4 for i in range(36)];adj=lambda i,j:A[i][j]if i<24 and j<24 else B[i-24][j-24]if min(i,j)>=24 else 0
 Q=lambda i,j:(2-adj(i,j)-int(col[i]==col[j])-sum(adj(i,z)*adj(j,z)for z in range(36)))
 rows=[];ty=[]
 for msk in words:
  w=[j for j in range(24)if msk>>j&1];assert len(w)==4 and sum(u[j]for j in w)%7==0
  S=Counter(col[j]for j in w);T=slot[tuple(sorted(u[j]for j in w))];sf=sum(v[j]for j in w)
  for i,j in I.combinations(range(24,36),2):
   if Q(i,j)<=0 or (sf+g[i-24]+g[j-24])%7:continue
   if any(S[c]+int(c==col[i])+int(c==col[j])!=2 for c in range(3)):continue
   rows.append(w+[i,j]);ty.append(T)
 n=len(rows);P=defaultdict(list);Trip=defaultdict(list);By=defaultdict(list);ByS=defaultdict(list)
 for y,w in enumerate(rows):
  for i,j in I.combinations(w,2):P[i,j].append(y)
  for q in I.combinations(w,3):Trip[q].append(y)
  By[ty[y]].append(y)
  for i in w:ByS[i,ty[y]].append(y)
 C=lambda ids:[(y,1)for y in ids];eq=[];ub=[]
 for i,j in I.combinations(range(36),2):eq.append((C(P[i,j]),Q(i,j)))
 for x in range(30):eq.append((C(By[x]),p[x]))
 for i in range(36):
  ys=[Counter(w)for w in bank[i if i<24 else 24+col[i]]];ids=list(range(n,n+len(ys)));n+=len(ys);eq.append((C(ids),1))
  for x in range(30):
   if ByS[i,x] or any(a[x]for a in ys):eq.append((C(ByS[i,x])+[(j,-a[x])for j,a in zip(ids,ys)if a[x]],0))
 for j in Trip.values():
  if len(j)>1:ub.append((C(j),1))
 assert [len(eq),len(ub)]==rec['dim'];colsum=[0]*n;rhs=0
 for name,table in [('la',eq),('mu',ub)]:
  seen=set()
  for r,c in rec[name]:
   assert 0<=r<len(table)and r not in seen;seen.add(r);assert name=='la' or c<=0
   expr,b=table[r];rhs+=b*c
   for j,a in expr:colsum[j]+=a*c
 excess=rhs-sum(max(0,z)for z in colsum);assert excess==rec['val']and excess>0
 print('CERTIFIED',f2,'raw six-rows',len(rows),'variables',n,'integer gap',excess)
if __name__=='__main__':
 C=json.loads((D/'certificates.json').read_text());
 for f in [112,168,1092]:certificate(D/'chart2-13.in',D/'mmeta2.in',C[str(f)],f)
