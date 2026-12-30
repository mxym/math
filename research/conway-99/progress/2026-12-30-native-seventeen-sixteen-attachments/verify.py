from pathlib import Path
from fractions import Fraction as F
from math import lcm
import json,sys,os,subprocess,tempfile,hashlib,runpy
P=Path(__file__).resolve().parent
num=lambda row:sum(x<<i for i,x in zip([128,64,0],map(int,row.split()),strict=True))
fmt=lambda g:f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'
sha=lambda v:hashlib.sha256(v).hexdigest()
dg=lambda vals:sha(('\n'.join(map(str,sorted(set(vals))))+'\n').encode())
def all_add(g):
 n=16;H=[[22 if i==j else -5 if g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1 else 4 for j in range(n)]for i in range(n)]
 E=[[F(z)for z in row]for row in H];I=[]
 for j in range(n):
  k=len(I);s=next((i for i in range(k,n)if E[i][j]),None)
  if s is None:continue
  E[k],E[s]=E[s],E[k];v=E[k][j];E[k]=[e/v for e in E[k]]
  for i in range(k+1,n):
   v=E[i][j]
   if v:E[i]=[a-v*b for a,b in zip(E[i],E[k])]
  I.append(j)
 r=len(I);assert r in(13,14);M=[[F(H[i][j])for j in I]+[F(i==j)for j in I]for i in I]
 for i in range(r):
  p=M[i][i];assert p>0;M[i]=[v/p for v in M[i]]
  for j in range(r):
   if j!=i and M[j][i]:
    v=M[j][i];M[j]=[a-v*b for a,b in zip(M[j],M[i])]
 Q=[row[r:]for row in M];d=lcm(*(v.denominator for row in Q for v in row));Q=[[int(x*d)for x in row]for row in Q]
 y=[4]*r;z=[4*sum(row)for row in Q];q=[sum(H[j][i]*v for i,v in zip(I,z))for j in range(n)]
 # Change in the row of products against all sixteen, per unit change in y_i.
 c=[[sum(H[j][ii]*Q[k][i]for k,ii in enumerate(I))for j in range(n)]for i in range(r)]
 old=0;ext=[]
 for k in range(1<<r):
  m=k^(k>>1)
  if k:
   i=(m^old).bit_length()-1;s=-9 if m>>i&1 else 9;y[i]+=s
   z=[v+s*row[i]for v,row in zip(z,Q)];q=[a+s*b for a,b in zip(q,c[i])]
  old=m
  if any(v not in(-5*d,4*d)for v in q):continue
  cost=sum(a*b for a,b in zip(y,z));assert cost>=0
  if (r==13 and cost<22*d)or(r==14 and cost==22*d):ext.append(g|(sum(1<<i for i,v in enumerate(q)if v<0)<<120))
 return r,ext
def main(W,S,front,fd):
 old=runpy.run_path(str(S/'verify.py'));expected=json.loads((front/'expected.json').read_text())
 if fd is None:
  fd=W/'active';fd.mkdir();subprocess.run([sys.executable,'-IBu',front/'verify.py',S,fd],check=True)
 forms={n:set()for n in(16,17)}
 for f,(l,h) in expected.items():
  n=17-int(f[0])
  if n not in forms:continue
  b=(fd/(f+'.rows')).read_bytes();assert sha(b)==h and len(b.splitlines())==l;forms[n].update(map(num,b.splitlines()))
 hashes,last,union=json.loads((P/'hashes.json').read_text())
 assert all(dg(v)==hashes[str(n)]for n,v in forms.items()) and [len(forms[n]) for n in (16,17)]==[204,2570]
 def run(*args,data=None):
  return subprocess.run(list(map(str,args)),input=data,capture_output=True,check=True)
 for exe,src in [('station',S),('exact17tri',front),('short17',front),('parity17',front),('canon17',P)]:
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-fsanitize=signed-integer-overflow,shift','-fno-sanitize-recover=all','-I',S,src/(exe+'.cpp'),'-o',W/exe],check=True)
 cert={}
 for f in sorted(P.glob('prices-*.json')):
  a=json.loads(f.read_text());assert set(a).isdisjoint(cert);cert.update(a)
 cnt=json.loads((P/'counts.json').read_text());assert len(cert)==148 and len(cnt)==35
 s=run(W/'station',16,17,data=''.join(map(fmt,sorted(forms[16]))).encode())
 kept=[num(row[5:])for row in s.stderr.splitlines()if row.startswith(b'PASS ')];ms=s.stdout.splitlines()
 assert len(kept)==183 and len(ms)==183 and set(kept)==set(map(int,cert))|set(map(int,cnt)) and not set(cert)&set(cnt)
 stats=[old['check'](g,m.decode(),cert[str(g)],16)for g,m in zip(kept,ms)if str(g)in cert];assert len(stats)==148
 print('PASS 204 source hosts, 21 interval exclusions and 148 prices',sum(a for a,b,c in stats),'terms',sum(c for a,b,c in stats),'columns min gap',min(b for a,b,c in stats),flush=True)
 survivors=set();total=[0,0]
 for g in sorted(map(int,cnt)):
  r,ext=all_add(g);l=len(ext);b=''.join(map(fmt,ext)).encode()
  for cmd in [(W/'exact17tri',17,1,1),(W/'short17',17,1),(W/'parity17',)]:b=run(*cmd,data=b).stdout
  n=len(b.splitlines());assert n==len(set(b.splitlines()));cs=set(map(num,run(W/'canon17',data=b).stdout.splitlines()));assert [r,l,n,len(cs)]==cnt[str(g)];survivors.update(cs);total[0]+=l;total[1]+=n
 print('PASS 35 exhaustive attachments:',total,'to',len(survivors),'different uncolored labels',flush=True)
 assert total[1]==3906 and len(survivors)==447 and dg(survivors)==last
 assert len(survivors&forms[17])==1 and len(survivors|forms[17])==3016 and dg(survivors|forms[17])==union
 print('PASS 2570 direct plus 447 extension representatives; 3016 distinct encodings to treat, not realizations')
if __name__=='__main__':
 old=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
 front=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else P.parent/'2026-12-30-native-seventeen-exact-front'
 fd=Path(sys.argv[3]).resolve()if len(sys.argv)>3 else None
 with tempfile.TemporaryDirectory()as t:main(Path(t),old,front,fd)
