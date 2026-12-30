from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from math import lcm
import hashlib,runpy,json,tempfile,subprocess,os,sys
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def num(row):
 a,b,c=map(int,row.split());return a<<128|b<<64|c
def fmt(g):return f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'
def bit(g,i,j):return g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1
def word(p,s):return sum(1<<i for i,x in enumerate(j for j,t in enumerate(p)for k in range(t))if (x&s).bit_count()%2)
def planes(p):
 w=[word(p,s)for s in range(8)]
 for a,b in combinations(w[1:],2):yield tuple(sorted([(a&b).bit_count(),(a&~b).bit_count(),(b&~a).bit_count()]))
def dis(s):
 p=[ord(x)-97 for x in s];v=[word(p,i)for i in range(1,len(p))];return not any(a&b for a,b in combinations((x for x in v if x.bit_count()==6),2))
def check(g,marked,w,n):
 B,L,U=zip(*(list(map(int,r.split(':')))for r in marked.split()));X=[(0,99,1)]+[(1<<i,22,1)for i in range(n)]+[((1<<i)|(1<<j),1 if bit(g,i,j)else 8,1)for i,j in combinations(range(n),2)]
 rows=X+[(m,-v,-1)for m,v,k in X];T=[(sum(1<<i for i in S),any(bit(g,i,j)for i,j in combinations(S,2)))for S in combinations(range(n),3)]
 rows += [(m,1 if q else 4,1)for m,q in T]+[(m,-3,-1)for m,q in T if not q];N=len(rows);tot=0;cc=[0]*len(B);seen=set()
 for i,v in w:
  assert type(i)==type(v)==int and v>0 and 0<=i<N+2*len(B)and i not in seen;seen.add(i)
  if i<N:
   m,u,sg=rows[i];tot+=v*u
   for j,b in enumerate(B):
    if b&m==m:cc[j]+=v*sg
  elif i<N+len(B):j=i-N;tot+=v*U[j];cc[j]+=v
  else:j=i-N-len(B);tot-=v*L[j];cc[j]-=v
 assert min(cc)>=0 and tot<0;return len(w),-tot,len(B)
def extensions(g):
 n=18;H=[[22 if i==j else -5 if bit(g,i,j)else 4 for j in range(n)]for i in range(n)];E=[list(map(F,y))for y in H];I=[]
 for j in range(n):
  k=len(I);i=next((i for i in range(k,n)if E[i][j]),None)
  if i is None:continue
  E[k],E[i]=E[i],E[k];v=E[k][j];E[k]=[x/v for x in E[k]]
  for i in range(k+1,n):
   v=E[i][j]
   if v:E[i]=[x-v*y for x,y in zip(E[i],E[k])]
  I.append(j)
 r=len(I);assert r==14;Q=[[F(H[i][j])for j in I]+[F(i==j)for j in I]for i in I]
 for j in range(r):
  v=Q[j][j];assert v>0;Q[j]=[x/v for x in Q[j]]
  for i in range(r):
   if i!=j:
    v=Q[i][j];Q[i]=[x-v*y for x,y in zip(Q[i],Q[j])]
 Q=[x[r:]for x in Q];d=lcm(*(x.denominator for row in Q for x in row));M=[[int(x*d) for x in row]for row in Q];prev=0;v=[4*sum(row)for row in M];y=[4]*r;out=[]
 for k in range(1<<r):
  m=k^(k>>1)
  if k:
   j=(m^prev).bit_length()-1;sg=-9 if m>>j&1 else 9;y[j]+=sg;v=[x+sg*z for x,z in zip(v,M[j])]
  prev=m
  if sum(x*z for x,z in zip(y,v))!=22*d:continue
  full=[sum(row[i]*x for i,x in zip(I,v))for row in H]
  if all(x in (-5*d,4*d)for x in full):out.append(g|(sum(1<<i for i,x in enumerate(full)if x<0)<<153))
 return out
def main(W):
 for nm in ('extend18','extend19','front17','front18','station'):
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-fsanitize=signed-integer-overflow,shift','-fno-sanitize-recover=all',P/(nm+'.cpp'),'-o',W/nm],check=True)
 forms=runpy.run_path(str(P/'profiles.py'))['forms']
 v=[p for p,ww in forms(17)if 9 not in ww and not any(s in {(1,5,5),(1,5,7),(3,3,5)}for s in planes(p))];assert len(v)==66 and all(max(p)<10 for p in v)
 q=W/'profiles';q.write_text(''.join(''.join(map(str,p))+'\n' for p in v))
 def ext(n):
  r=subprocess.run([W/f'extend{n}',q],check=True,capture_output=True);print(r.stderr.decode().strip(),flush=True);d={}
  for l in r.stdout.decode().splitlines():
   name,*keys=l.split();assert name not in d and len(keys)==len(set(keys));d[name]=keys
  q.write_text('\n'.join(sorted(d))+'\n');return d
 f18=ext(18);f19=ext(19);assert len(f18)==185 and len(f19)==539
 targets={s:k for s,k in f19.items()if dis(s)};assert len(targets)==303
 tags=['q21222233','q21113333','xbbbbbbbbbbbbbbbd','xdbbbbbbbbbbbbbbb','q11232323','q11142332','xaaaaaaaccccccccc'];drops=[]
 for tag in tags:
  drop={s for s,ks in targets.items()if (tag[1:]in ks if tag[0]=='x'else any(tag[1:]in f18[k]for k in ks))};drops.append(len(drop))
  for s in drop:del targets[s]
 assert drops==[258,21,9,6,5,2,1] and list(targets)==['aaaaabbbabbbabbbbaaaabbbabbbabbb'] and 'aaacbbbbbbbbcccc'in next(iter(targets.values()));print('PASS code covering 303, seven classes',drops,'one final profile',flush=True)
 assert sha((P/'rulings.tsv').read_bytes())=='72c0e1bd4e35aa3b75ef0243cea7790e6b19e7221d38981a88a9173f06ec5fb0'
 wt=json.loads((P/'prices.json').read_text());stat=[]
 def physical(G,n,whole):
  if not G:return
  s=subprocess.run([W/'station',str(n),str(whole)],input=''.join(map(fmt,G)).encode(),capture_output=True,check=True);gs=[num(x[5:])for x in s.stderr.splitlines()if x.startswith(b'PASS ')];m=s.stdout.splitlines();assert len(gs)==len(m) and set(gs)<=set(G);print('station',n,len(G),'to',len(gs),flush=True)
  for g,line in zip(gs,m):stat.append(check(g,line.decode(),wt.pop(f'{n}/{g}'),n))
 for tag,count in zip(tags+['xaaacbbbbbbbbcccc'],[0,0,0,0,1,0,2,7]):
  n=17 if tag[0]=='q'else 18;sig=tag[1:];z=int(sig[0])if n==17 else ord(sig[0])-97
  s=subprocess.run([W/f'front{n}',sig,P/'rulings.tsv'],capture_output=True,check=True);raw=list(map(num,s.stdout.splitlines()));assert len(set(raw))==len(raw)==count and s.stderr.splitlines()[-1].startswith((b'DONE',b'impossible'));print('chart',tag,count,s.stderr.splitlines()[-1].decode(),flush=True)
  G=[sum(bit(g,i+z,j+z)<<(j*(j-1)//2+i)for j in range(n-z)for i in range(j)) for g in raw]
  if count!=7:physical(G,n-z,n)
  else:
   Y=list(map(extensions,G));print('rank-preserving additions',list(map(len,Y)),flush=True);assert list(map(len,Y))==[0,2,0,2,0,6,2];physical(sum(Y,[]),19,19)
 assert not wt and len(stat)==11;print('PASS all nineteen-label possibilities; prices/terms/columns/min gap',len(stat),sum(x for x,y,z in stat),sum(z for x,y,z in stat),min(y for x,y,z in stat),flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as W:main(Path(W))

