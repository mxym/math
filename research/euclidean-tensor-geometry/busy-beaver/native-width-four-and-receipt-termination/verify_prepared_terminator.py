T=( "1RC1RB","0LE0RB","0RG0RD","0LC0RG","0LF1RA","1LF1LA","1LB0RH","0LC1RZ")
def run(q,h,S,n):
 S=set(S)
 for i in range(n):
  assert q!='Z'
  w,d,q=T[ord(q)-65][3*(h in S):][:3]
  if w=='1':S.add(h)
  else:S.discard(h)
  h+=1 if d=='R' else -1
 return (q,h,S)
def beta(l):
 return 2 if l in (1,3,4) else 0
def rec(p,m,a):
 assert p+a<=4 and p>=1
 if p==1:return m+1,5+a+beta(a+1)
 y=1
 U=(2*p+1)*m+1+beta(p-1)
 for i in range(m+1):
  y,b=rec(p-1,y,0 if i<m else a+1)
  U+=b
 return y,U
assert run('A',0,[],2)==('G',2,{0})
n=0
for p,M in ((1,24),(2,14),(3,9),(4,6)):
 for m in range(1,M+1):
  for a in range(5-p):
   for h in (-7,0,3):
    t={h+a+2,h+a+3,h+a+5}
    S=set(range(h-p-m,h-p))|{h+k for k in range(1,a+1)}|t
    j=h+a+1
    M2,N=rec(p,m,a)
    outbank=set(range(j-p-a-M2,j-p-a))
    k=p+a==4
    assert run('G',h,S,N-2*k)==('Z' if k else 'G',j,outbank|t|({j-1} if k else set()))
    if p==4:
     assert N-2==64*4**(m+1)-128*2**(m+1)+22*m+79
     assert M2+1==2**(m+3)-2
    n+=1
print(n,'full hierarchy and actual stop checks')
