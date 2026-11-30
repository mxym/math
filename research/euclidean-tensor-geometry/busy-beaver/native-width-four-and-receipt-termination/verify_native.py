T=('1LD1RB','0LE0RB','0LH0RC','1RE0RG','0LF1RC','1LF1LA','1LB0RF','0RG1RA')
def run(q,h,S,n):
 S=set(S)
 for i in range(n):
  assert q!='Z'
  w,d,q=T[ord(q)-65][3*(h in S):][:3]
  if w=='1':S.add(h)
  else:S.discard(h)
  h+=1 if d=='R' else -1
 return (q,h,S)
assert run('A',0,[],21)==('G',3,{-3,-2})
assert run('A',0,[],52314)==('G',4,set(range(-119,0)))
for m in range(1,30):
 for p in range(1,35):
  for t in (set(),{1},{1,2,4,7},{2,3,8}):
   x=-p-m;S=t|set(range(x,-p))
   if p==1:
    a=0
    while a+1 in t:a+=1
    assert run('G',0,S,15+a)==('G',1+a,(S|{-1})-set(range(1,a+1)))
   else:
    assert run('G',0,S,(2*p+1)*m+5)==('G',-m-1,t|{x-2,x-1,0})
def rec(p,m):
 if p==1:return m+1,15
 l=(2*p+1)*m+6;y=2
 for _ in range(m+1):
  y,k=rec(p-1,y)
  l+=k
 return y,l
cnt=0
for p,M in ((1,15),(2,10),(3,7),(4,3)):
 for m in range(1,M+1):
  for a in range(6):
   y,l=rec(p,m);h=a+1;t={h+1,h+3}
   S=set(range(-p-m,-p))|set(range(1,a+1))|t
   assert run('G',0,S,l+a)==('G',h,t|set(range(-p-y+1,-p+1)))
   cnt+=1
print('3,944 finite raw/base cases,',cnt,'complete hierarchies + exact startup cover')
