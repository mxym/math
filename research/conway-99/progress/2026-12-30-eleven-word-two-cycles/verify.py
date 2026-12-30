from pathlib import Path
from itertools import combinations
import sys,os,subprocess,tempfile,runpy,json
P=Path(__file__).resolve().parent
def dl(a,b):return sum(x*y for x,y in zip(a,b))
def check(old):
 g=18264539859648512
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'marks';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',old/'marks.cpp','-o',exe],check=True)
  gg,*m=subprocess.check_output([exe],input=f'{g}\n',text=True).split();assert int(gg)==g;marks=[list(map(int,s.split(':')))for s in m]
 A=runpy.run_path(str(old/'verify.py'))['props'](g,[q[0]for q in marks],11)
 H,B,U,W,V,E,D=A;assert B==[q[0]for q in marks]and U==[q[2]for q in marks];n=len(B);ix={b:i for i,b in enumerate(B)}
 K=[[22 if i==j else 1 if H[i][j]<0 else 8 for j in range(11)]for i in range(11)]
 F=[]
 for u in range(2048):
  if u.bit_count()!=6:continue
  s=[1 if u>>j&1 else -1 for j in range(11)];t=[dl(s,row)for row in K]
  if dl(s,t)!=92 or all(v in (-6,8)for v in t):continue
  f=[(b&u).bit_count()-b.bit_count()//2 for b in B];assert all(a in(-1,0,1)for a in f);F.append(f)
 Adj=[[v<0 for v in row]for row in H];dg=list(map(sum,Adj));order=sorted(range(11),key=lambda i:(dg.count(dg[i]),i));perm={};used=set()
 def aut(j):
  if j==11:yield tuple(perm[i]for i in range(11));return
  k=order[j]
  for v in range(11):
   if v in used or dg[k]!=dg[v]or any(Adj[k][a]!=Adj[v][b]for a,b in perm.items()):continue
   perm[k]=v;used.add(v);yield from aut(j+1);used.remove(v);del perm[k]
 group=list(aut(0));maps=[[ix[sum(((b>>i)&1)<<p[i]for i in range(11))]for b in B]for p in group]
 def orbit(tab,kind):
  allow=set(tab);lab={};O=[]
  for x in tab:
   if x in lab:continue
   j=len(O)
   v=({p[x] for p in maps}if kind==0 else{tuple(sorted(p[z]for z in x))for p in maps});assert v<=allow and not v.intersection(lab)
   O.append(v);lab.update(dict.fromkeys(v,j))
  return O,lab
 bs,idx=orbit(range(n),0);pairs=[]
 for j in range(n):
  for i in range(j+1):
   if B[i]&B[j]or (i==j and U[i]<2):continue
   delt=-8*D-dl(W[i],V[j])
   if delt*delt<=(28*D-E[i])*(28*D-E[j]):pairs.append((i,j))
 es,ii=orbit(pairs,1);n1=len(bs);k=n1+len(es);eq=set();ineq=set()
 def row():return [0]*k
 def put(r,v,iseq=False):(eq if iseq else ineq).add(tuple(r+[v]))
 for l in range(4):
  for S in combinations(range(11),l):
   m=sum(1<<j for j in S);r=row()
   for i,ws in enumerate(bs):r[i]=sum((B[j]&m)==m for j in ws)
   if l<3:put(r,99 if l==0 else 22 if l==1 else 1 if H[S[0]][S[1]]<0 else 8,True)
   else:
    a=all(H[i][j]==4 for i,j in combinations(S,2));put(r,4 if a else 1)
    if a:put([-x for x in r],-3)
 for i,ws in enumerate(bs):r=row();r[i]=1;put(r,min(U[j]for j in ws))
 rep={min(o) for o in bs};ne={b:[]for b in rep}
 for j,ws in enumerate(es):
  for x,y in ws:
   if x in ne:ne[x].append((y,n1+j))
   if y in ne:ne[y].append((x,n1+j))
 for b,p in ne.items():
  j=idx[b]
  for l in range(-1,11):
   if l>=0 and B[b]>>l&1:continue
   r=row();r[j]=-(14 if l==-1 else 4)
   for y,k0 in p:r[k0]+=int(l==-1 or B[y]>>l&1)
   put(r,0,True)
  for f in F:
   if not f[b]:continue
   r=row();r[j]=-(2 if f[b]>0 else 1)
   for y,k0 in p:r[k0]+=int(f[y]==f[b])
   put(r,0)
 for f in F:
  s=row();l=row()
  for j,ws in enumerate(es):s[n1+j]=sum(f[x]==f[y]==-1 for x,y in ws);l[n1+j]=sum(f[x]==f[y]==1 for x,y in ws)
  put(s,1);put([a-b for a,b in zip(l,s)],1,True)
 # One redundant positive equality permits safe integer approximation in discovery; no numerical step occurs in this replay.
 en=[tuple([len(o)for o in bs+es]+[792]),*sorted(eq)];rows=en+[tuple(-v for v in a)for a in en]+sorted(ineq)
 coeff=[0]*(k+1);w=json.loads((P/'price.json').read_text());seen=set()
 for i,h in w:
  assert type(i)==type(h)==int and 0<=i<len(rows)and i not in seen and h>0;seen.add(i)
  for j,x in enumerate(rows[i]):coeff[j]+=h*x
 assert (n,len(pairs),len(group),len(bs),len(es),len(F),len(eq),len(ineq))==(259,4615,12,43,489,39,241,356)
 assert len(w)==139 and coeff[-1]==-165543 and min(coeff[:-1])==2
 print('PASS',len(F),'unit 123 fields;',n,'marks and',len(pairs),'adjacent mark pairs;',len(w),'integer terms, minimum coefficient',min(coeff[:-1]),'right side',coeff[-1])
if __name__=='__main__':check(Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-hoffman-binary-eleven')
