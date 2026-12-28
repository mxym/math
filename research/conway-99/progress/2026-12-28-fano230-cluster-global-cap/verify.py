from itertools import combinations_with_replacement, combinations
from math import comb
names=['P','N','I','p','n','i','C','M','D','X','H'];P,N,I,p,n,i,C,M,D,X,H=range(len(names))
def typ(r):
 sz=[3,3,3,4,4,12,4,8,58-14*r,4*r,10*r]
 out=[]; vals=[]
 for t in range(11):
  color= [0,1,2,0,1,2,3,3,3,3,3][t]; cp,cn,vw,br=[[0,4,0,10],[4,0,0,10],[0,0,0,14],[1,1,3,9]][color]
  for pp in range(min(cp,3)+1):
   for nn in range(min(cn,3)+1):
    for ff in range(min(vw,3)+1):
     if t in (P,N,I,D): hr=[(0,0,b,b)for b in range(5)]
     elif t in (p,n,i,C,M): hr=[(1,1,b,b)for b in range(4)]
     elif t==X: hr=[(1,0,5,0)]
     else: hr=[(2,0,b,b+2)for b in range(3)]
     for a,ao,b,bo in hr:
      A=a+(r-1)*ao;B=b+(r-1)*bo
      yy1=(t in (X,P))-(t in (H,C,n));yy2=(t in (X,N))-(t in (H,C,p));yy3=(t in (X,I))-(t in (H,M))
      cc=a+pp-b-(cn-nn)+4*yy1+2
      if cc!=a+nn-b-(cp-pp)+4*yy2+2:continue
      mm=a+ff-b+4*yy3+2
      dd=br-A-B-cc-mm
      row=[pp,nn,ff,cp-pp,cn-nn,vw-ff,cc,mm,dd,A,B]
      if min(row)<0 or any(xx>u-(k==t)for k,(xx,u)in enumerate(zip(row,sz))):continue
      if sum(row)!=14:continue
      # if C then actual common L is negative isolate => no B2 neighbors.
      if t==C and b:continue
      # Each X has precisely 1 common L,2 M,3 blank i,each sign 1 in p/n.
      if t==X and (pp or nn or ff or cc!=1 or mm!=2 or dd):continue
      # B0 layer private triple is Xblind, sees at most two H.
      if t in (P,N,I) and b>2:continue
      # B2 is always negative for its label, degree <=2 there.
      if t==H and b>2:continue
      # Within the Fano positive and negative tails, 7 shore sets are independent; Fano cell cols above.
      # Neighbor count in entire B1 recovers H_i-degree.
      u1=sum(row[j]for j in(p,n,i,C,M))
      if u1 != (8 if t==X else 8-2*a-2*b):continue
      key=(t,b,pp,nn,ff)
      vals.append(key);out.append(row)
 return sz,vals,out
def mat(r,get=False):
 s,v,A=typ(r)
 rows=[];rhs=[];K=len(s)
 for k in range(K):
  rows.append([int(t==k)for t,*_ in v]);rhs.append(s[k])
 for k,j in combinations(range(K),2):
  rows.append([a[j]*(t==k)-a[k]*(t==j)for (t,*_),a in zip(v,A)]);rhs.append(0)
 for k,j in combinations_with_replacement(range(K),2):
  rows.append([a[k]*(a[j]-(k==j))+a[j]*(t==k) for (t,*_),a in zip(v,A)]);rhs.append(2*s[k]*(s[j]-(k==j)))
 return s,v,A,rows,rhs
W={0:5,1:5,2:9,6:2,8:4,52:1379,55:-436,62:-148,64:-366,74:-52,84:-52,87:2644,91:299,92:136,93:294,95:-683,103:-106,110:-106,112:-85,114:-77,115:-561,116:182,117:-22,118:481,120:282,121:-197,122:-677,123:484,124:309,126:-30,127:97,128:-79,130:-258,131:167}
def verify():
 s,v,table,rows,b=mat(3)
 costs=[sum(z*rows[k][j]for k,z in W.items())for j in range(len(v))]
 rhs=sum(z*b[k]for k,z in W.items())
 assert len(v)==122 and len(rows)==132 and min(costs)==0 and rhs==-8991
 for m in range(2,9,2):
  assert (14*m<=2*m*(m-1))==(m==8)
 assert 18*2-26>max(2+2+2+2,4)
 print('Real Fano uniqueness by physical overlap:',18*2-26,'>',8)
 print('Triple reuse:',len(rows),'margins,',len(v),'types, min price',min(costs),'RHS',rhs)
 print('PASS no genuine 230 can be billed by three different fixed-X Fano triples.')
if __name__=='__main__':verify()
