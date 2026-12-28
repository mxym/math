import runpy,itertools,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
g=runpy.run_path(str(Path(__file__).with_name('native.py'))); A=g['A'];Z=g['zz'];R=g['row'];ids=g['ids']; S=[1]*8+[-1]*8
K=('0667995919393498','0995766939394189')
SW=(1,0,2,6,5,4,3,8,7,9)
def chart(k,sw):
 B=tuple(map(int,k));fs=tuple(S)
 if sw:B=tuple(SW[t]for t in B);fs=tuple(-u for u in S)
 p,q,x,y=[B.index(t)for t in(0,1,8,7)];assert (fs[p],fs[q],fs[x],fs[y])==(1,-1,-1,1)
 seq=(p,q,x,y)+tuple(i for i in range(16)if i not in(p,q,x,y))
 return tuple(sum(1<<j for j,v in enumerate(seq)if A[v]&1<<i)for i in seq),tuple(B[i]for i in seq),tuple(fs[i]for i in seq),seq
def masks(ch,oth):
 # masks as viewed on ch, for every private point of oth
 a,b,f,seq=ch;aa,bb,ss,_=oth
 # universal113 map if chart sign reversal
 mm=[sum(1<<i for i,v in enumerate(seq)if m>>v&1)for m in g['res']]
 out=[]
 for j in range(4,16):
  t=bb[j];sj=ss[j];want=aa[j]&15;M=[]
  for m in mm:
   if m&15!=want:continue
   # conditions f+h = a-w-d_x+d_y at point outside f
   v=-(m&1)+((m>>1)&1)-Z[t]+2*((m>>2)&1)-2*((m>>3)&1)
   if v!=2*sj:continue
   cnt=Counter(b[i]for i in ids(m))
   if t!=9 and any(n>R[t][u]for u,n in cnt.items()):continue
   if t==9 and (cnt[0]or cnt[1]or cnt[2]+cnt[3]+cnt[4]>2 or cnt[2]+cnt[5]+cnt[6]>2):continue
   if any(b[i]!=9 and sum(b[v]==t for v in ids(a[i]))>=R[b[i]][t]for i in ids(m)):continue
   if any((a[i]&m).bit_count()>2-((m>>i)&1)for i in range(16)):continue
   M.append(m>>4)
  out.append(M)
 return out
def solve(c,h,limit=100000000):
 a,b,f,_=c;v,u,s,_=h;rd=masks(c,h);cd=masks(h,c)
 if any(not M for M in rd+cd):return 0,0,0,[]
 nodes=nb=ok=0;out=[];order=sorted(range(12),key=lambda j:len(rd[j]));picks=[None]*12
 # Encode column domains by bitset, using row selections to trim.
 tables=[];dom=[]
 for M in cd:
  d=2**len(M)-1;dom.append(d);tabs=[]
  for i in range(12):
   one=sum(1<<j for j,m in enumerate(M)if m>>i&1);tabs.append((one^d,one))
  tables.append(tabs)
 def go(dep,ds):
  nonlocal nodes,nb,ok
  if nodes>=limit:raise RuntimeError('uncovered search budget')
  nodes+=1
  if dep==12:
   nb+=1
   A28=list(a)+[0]*12
   for j,m in enumerate(picks):
    new=j+16;z=v[j+4];A28[new]=(z&15)|((z>>4)<<16)|(m<<4)
    for i in ids(A28[new]&65535):A28[i]|=1<<new
   if any((A28[i]&A28[j]).bit_count()>2-(A28[i]>>j&1)for i,j in itertools.combinations(range(28),2)):return
   BB=b+u[4:];known=[[sum(BB[j]==t for j in ids(A28[i]))for t in range(10)]for i in range(28)]
   if any(n>R[BB[i]][t]for i in range(28)if BB[i]!=9 for t,n in enumerate(known[i])):return
   if any(z[2]+z[3]+z[4]>2 or z[2]+z[5]+z[6]>2 for i,z in enumerate(known)if BB[i]==9):return
   ok+=1;out.append(A28);return
  j=order[dep]
  for m in rd[j]:
   nx=[dd&tables[i][j][(m>>i)&1]for i,dd in enumerate(ds)]
   if all(nx):picks[j]=m;go(dep+1,nx)
 go(0,dom);return nodes,nb,ok,out
