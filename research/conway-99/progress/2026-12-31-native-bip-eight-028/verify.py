"""Exact replay: native K4,4 phases and their separation from matching receipts."""
from itertools import combinations as C,combinations_with_replacement as CR
from math import gcd
from pathlib import Path
import json
S=51
def pop(): 
 Q={0:17,15:3,240:3}
 for i,j in C(range(8),2):Q[1<<i|1<<j]=5 if (i>>2)==(j>>2) else 1
 return Q
Q=pop()
def ph(m,s=S):return ((m&s).bit_count()-(m&~s).bit_count())//2
def psd(H):
 while H:
  a=H[0][0]
  if a<0 or (a==0 and any(H[0])):return False
  if a:
   H=[[a*H[i][j]-H[i][0]*H[j][0]for j in range(1,len(H))]for i in range(1,len(H))]
   g=gcd(*(t for row in H for t in row))
   if g>1:H=[[t//g for t in row]for row in H]
  else:H=[row[1:]for row in H[1:]]
 return True
def phase_rows():
 return [b for b in range(256)if ((b&15).bit_count(),(b>>4).bit_count()) in ((2,0),(0,2),(1,3),(3,1)) and (b&~S).bit_count()-(b&S).bit_count()==2]
def neg(u):return ((u&51)<<2)|((u&204)>>2)
def graphs():
 F=phase_rows()
 return [a+b for a in CR(F,2)for b in CR(sorted(map(neg,F)),2)if all(sum(y>>i&1 for y in b)-sum(x>>i&1 for x in a)==(1 if S>>i&1 else -1)for i in range(8))]
def model(R):
 G={(i,j)for i,j in C(range(12),2) if (i//4!=j//4 if j<8 else (R[j-8]>>i&1 if i<8 else i//2==j//2))}
 H=[[22 if i==j else -5 if tuple(sorted((i,j)))in G else 4 for j in range(12)]for i in range(12)]
 assert psd(H)
 B=[s+256*b for s in sorted(Q)for b in range(16)if (b&3).bit_count()-(b>>2).bit_count()==ph(s)]
 B=[b for b in B if psd([row+[9*(b>>i&1)-2]for i,row in enumerate(H)]+[[9*(b>>i&1)-2 for i in range(12)]+[28]])]
 A=[];y=[];U=[];u=[]
 for k,t in sorted(Q.items()):A.append([int((b&255)==k)for b in B]);y.append(t)
 for j in range(8,12):
  A.append([b>>j&1 for b in B]);y.append(22)
 for i,j in C(range(12),2):
  if j<8:continue
  A.append([(b>>i&1)*(b>>j&1)for b in B]);y.append(1 if(i,j)in G else 8)
 for ss in C(range(12),3):
  if ss[-1]<8:continue
  m=sum(1<<i for i in ss);e=any(x in G for x in C(ss,2));v=[int(b&m==m)for b in B]
  U.append(v);u.append(1 if e else 4)
  if not e:U.append([-a for a in v]);u.append(-3)
 return B,A+[[-e for e in row]for row in A]+U,y+[-w for w in y]+u
def main():
 phases=[i for i in range(256)if (i&15).bit_count()==2 and (i>>4).bit_count()==2]
 assert sum(Q.values())==99 and len(phases)==36
 for s in phases:
  assert all((m.bit_count()&1)==0 and abs(ph(m,s))<=1 for m in Q)
  assert [sum(n for m,n in Q.items()if ph(m,s)==a)for a in [-1,0,1]]==[14,71,14]
  assert [sum(n*ph(m,s)for m,n in Q.items()if m>>i&1)for i in range(8)]==[7 if s>>i&1 else -7 for i in range(8)]
 src=json.loads((Path(__file__).parent/'prices.json').read_text());GG=graphs()
 assert len(phase_rows())==10 and len(GG)==len(src)==33
 cols=terms=0;mn=None
 for R,p in zip(GG,src):
  B,V,r=model(R);assert p and len({i for i,w in p})==len(p) and all(0<=i<len(V)and type(w)==int and w>0 for i,w in p)
  assert min(sum(w*V[i][j]for i,w in p)for j in range(len(B)))>=0
  gap=-sum(w*r[i]for i,w in p);assert gap>0;mn=gap if mn is None else min(mn,gap)
  cols+=len(B);terms+=len(p)
 print('PASS: 36 signed phases; 10 exterior signatures at +7; 33 matching diagrams; columns/terms/min deficit',cols,terms,mn)
if __name__=='__main__':main()
