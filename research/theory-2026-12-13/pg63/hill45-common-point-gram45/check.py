from fourier import *
from pathlib import Path
import json
def basis(rows):
 A=[row[:]for row in rows]
 piv=[]
 for j in range(len(A[0])-1):
  k=len(piv)
  idx=next((i for i in range(k,len(A))if A[i][j]),None)
  if idx==None:continue
  A[k],A[idx]=A[idx],A[k]
  A[k]=[z*A[k][j]%3 for z in A[k]]
  for i in range(len(A)):
   if i==k or not A[i][j]:continue
   t=A[i][j];A[i]=[(u-t*v)%3 for u,v in zip(A[i],A[k])]
  piv.append(j)
 assert all(not any(x)for x in A[len(piv):])
 u=[0]*(len(A[0])-1)
 for i,j in enumerate(piv):u[j]=A[i][-1]
 out=[]
 for z in range(len(u)):
  if z not in piv:
   d=[0]*len(u);d[z]=1
   for i,j in enumerate(piv):d[j]=-A[i][z]%3
   out.append(d)
 return u,out
def getrows(L):
 b,h=profile(L)
 W=[p for p in F if h[p]==18]
 B=[p for p in F if h[p]==15]
 D=[p for p in F if h[p]==9]
 P=B+D
 E=[tuple(P.index(p)for p in l if h[p]==15)for l in lines()if sorted(h[p]for p in l)==[15,15,18,18]]
 u,M=basis([even[p]+[1]for p in W])
 assert len(M)==16
 aff=[(dot(u,even[p])-1)%3 for p in P];rows=[[dot(a,even[p])for p in P]for a in M]
 assert rk(rows)==16
 return P,E,aff,rows
def geom(L):
 b,h=profile(L);coords=[p for p in F if h[p]==15]+[p for p in F if h[p]==9]
 k=b.index(1)
 cap=[tuple((x[j]-x[k]*b[j])%3 for j in range(6)if j!=k)for i,x in enumerate(Hill)if not (L>>i&1)]
 pairs=[]
 for line in lines():
  cols=[coords.index(p)for p in line if h[p]!=18]
  s=(sum(h[p]for p in line)-45)//3
  pairs.append((line,cols,s))
 T=[]
 for p in coords:
  rows=[(next(u for u in l if u!=p),cols,s)for l,cols,s in pairs if p in l]
  ok={tuple(-dot(u,x)**2%3 for u,v,w in rows)for x in cap if not dot(p,x)}
  assert len(ok)==h[p]
  T.append((rows,ok))
 return T

def orbits():
 inds={x:i for i,x in enumerate(Hill)}
 act=[[inds[norm(matmul(g,x))]for x in Hill]for g in G]
 assert all(rank(g)==6 for g in G)and all(sorted(a)==list(range(56))for a in act)
 seen={int(s.split()[1])for s in Path('verify.log').read_text().splitlines()if s.startswith('ROW ')and s.split()[2]=='1'}
 out=[]
 while seen:
  u=min(seen);orb={u};Q=[u]
  for z in Q:
   bits=[i for i in range(56)if z>>i&1]
   for a in act:
    y=mask(a[i]for i in bits)
    if y not in orb:orb.add(y);Q.append(y)
  out.append(u)
  print('ORBIT',u,len(orb),len(orb&seen),sha256(repr(Q).encode()).hexdigest())
  seen-=orb
 assert out==[6107236932,6912543368]
 return out
def study(L):
 s=lambda r:''.join(map(str,r))
 P,E,o,R=getrows(L);gate=geom(L)
 assert len(E)==308 and len(set(E))==308
 data=('\n'.join(map(s,[o]+R))+'\n'+'\n'.join('%d %d'%e for e in E)+'\n').encode()
 print('INPUT',L,sha256(data).hexdigest())
 raw=subprocess.check_output(['./trial'],input=data)
 rows=raw.decode().splitlines()
 assert rows[-1]=='END 43046721 '+str(len(rows)-1)
 print('NATIVE',L,rows[-1],sha256(raw).hexdigest())
 stat=Counter();detail=[];prefix=[];last=-1
 for line in rows[:-1]:
  id,text=line.split()
  idx=int(id);rho=list(map(int,text))
  assert idx>last
  last=idx
  coef=[idx//3**(15-i)%3 for i in range(16)]
  assert all((t+dot(col,coef))%3==z for col,t,z in zip(zip(*R),o,rho))
  assert all((rho[a],rho[b])!=(1,1) for a,b in E)
  def match(i):
   D,W=gate[i]
   w=tuple((s+8-sum(rho[j]for j in c))%3 for p,c,s in D)
   return w in W
  H=[i for i in range(66)if rho[i]==1]
  Z=[i for i in range(66,77)if rho[i]==2]
  fail=[i for i in H if not match(i)]
  dpass=[i for i in Z if match(i)]
  key='reject' if fail else ('liveB' if H else ('liveD' if dpass else 'no46'))
  stat[key]+=1
  if idx<27*6561:prefix.append((idx,key))
  detail.append([idx,text,key,H,Z,fail,dpass])
 print('PREFIX',prefix)
 print('PROFILE',L,sorted(stat.items()))
 for label in ['no46','liveB','liveD']:
  samples=[z for z in detail if z[2]==label]
  if samples:print('SAMPLE',*samples[0])
 data=(json.dumps(detail,separators=(',',':'))+'\n').encode()
 print('DETAIL',L,len(data),sha256(data).hexdigest())
 Path(str(L)+'.json').write_bytes(data)
def run():
 subprocess.run(['g++','-std=c++17','-O3','split.cpp','-o','trial'],check=True)
 for L in orbits():study(L)
 print('PASS')
if __name__=='__main__':run()
