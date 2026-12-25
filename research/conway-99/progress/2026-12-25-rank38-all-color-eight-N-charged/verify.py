"""Integer replay of the all-color charged 337 fiber price. Standard library only."""
from itertools import combinations_with_replacement as CM, product
from math import comb,isqrt
def sq(n,s):
 a,r=divmod(s,n)
 return n*a*a+r*(2*a+1)
def T(n,k):
 return (sq(k,n)-n)//2
def L(m,b):
 return 14*comb(m,2)+b*(m-1)-T(b,2)-min(T(x,4)+T(16*m+2*b-x,20)+T(8*m+4*b-x,20)+T(9*m-5*b+x,51)for x in range(4*m+1))
def hat(t):
 a,c,F,W={14:(6,-3,97,20),15:(6,-4,87,24),16:(6,-4,80,28),17:(7,-4,51,32)}[t]
 q=2*(2*a-9*c-3*t);p=4*(3*a+c-t);h0=4*(-2*a+c+t);ret=[]
 for b2 in range(2*t+1):
  h=h0-b2;xp=-4*p-4*q-2*h;xh=-4*h-4*q-2*p;D=-11*q-p-h;J=isqrt(16*F)
  u=min(sq(2,p)+sq(2,h)+sq(4,j)+sq(20,xp-j)+sq(20,xh-j)+sq(51,D-xp-xh+j)for j in range(-J,J+1))
  ret.append((4*(F+2*W)-u)//2)
 assert all(x>=y for x,y in zip(ret,ret[1:]))
 return ret
def face(t,rs):
 a,b,c,d,e,_=(rs.count(i)for i in range(7,13))
 if t==15:
  p=[96]
  if d+e:p.append(100)
  if a:p.append(118)
  if b:p.append(106)
  if c:p.append(108)
  if a>=2:p.append(136)
  if a and b+c:p.append(128)
  if b+c>=3:p.append(118)
  if b+c>=4:p.append(124)
  return max(p)
 if t==16:
  p=[112]
  if a:p.append(136)
  if b:p.append(124)
  if c:p.append(126)
  if a>=2:p.append(150)
  if a and b+c:p.append(143)
  if b>=2:p.append(134)
  if b and c:p.append(133)
  if c>=2:p.append(135)
  if b and d:p.append(125)
  if b>=3:p.append(142)
  if b>=2 and c:p.append(140)
  if b and c>=2:p.append(142)
  if c>=3:p.append(143)
  if d+e>=3:p.append(123)
  return max(p)
 return {14:80,17:128}[t]
def main():
 # Integer fixed native/spherical inputs (proved in the linked references).
 assert max(L(19,b)for b in range(1,20))==30
 dig=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>=2]
 assert min(map(sum,dig))==4
 for n in [(3,)*6,(2,3,3,3,3,4)]:
  base=sum(x*(x-1)for x in n)
  assert base+2*min(n)-7>=35
  assert base+5*min(n)-14>=34
  assert base+min(sum(a*b for a,b in zip(n,y))for y in dig)-14>=32
 # At normalized one-face price below 100, the two 15-corners each have W<=25.
 assert [(a,b)for a in range(24,52)for b in range(a,52)if 2*(a+b)<100]==[(24,24),(24,25)]
 assert (10-19)%7 not in (0,2) and (11-19)%7 not in (0,2)
 h={t:hat(t)for t in [14,15,16,17]}
 assert [h[t][:7]for t in h]==[[225,218,211,203,195,182,169],[226,219,208,196,184,169,154],[212,204,196,187,178,164,147],[203,195,183,170,157,143,129]]
 assert 128+3*12+8>h[17][3]
 Z=[0,1,2,3,4,5,6,6,6,6,6,6,5,5,4,4,2,2,1]
 eq=[];bcap={}
 for t in range(19):
  K=min(t,{15:12,16:8,17:4,18:1}.get(t,t))
  for k in range(K+1):
   # z<=Z[t] follows by selecting a bad endpoint whenever a component contains one.
   cap=min(t+k,2*Z[t],Z[t]+k)
   if t==18 and k==1:cap=0
   if t==17 and k==4:cap=min(cap,2)
   if t in h:
    V=min(face(t,rs)+sum(rs)for rs in CM(range(7,13),k))
    cap=max((b for b in range(cap+1)if V<=h[t][b]),default=-1)
   bcap[t,k]=cap
   assert cap<0 or 11*t+3*k+cap<=201,(t,k,cap)
   if cap>=0 and 11*t+3*k+cap==201:eq.append((t,k,cap))
 assert [bcap[t,k]for t,k in [(14,14),(15,11),(15,12),(16,8),(17,4),(18,1)]]==[5,1,0,1,2,0]
 assert eq==[(14,14,5),(15,12,0),(16,8,1),(17,4,2),(18,1,0)]
 assert 8*2-11-1==4 and 201*4158==835758
 print('PASS charged full rank38: 8N >= 11B + H26 - 835758; no bad-bad term. Necessary exact-equality (t,k,b):',eq)
if __name__=='__main__':main()
