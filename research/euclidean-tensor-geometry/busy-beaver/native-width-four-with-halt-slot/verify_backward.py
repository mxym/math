T=("1RH1RB","0LE0RB","0RD1RG","1RF1RZ","0LF0RA","1LF1LA","1LB0RG","1RC1LH")
def run(q,h,S,N,expected_r=None):
 S=set(S);used=set()
 for _ in range(N):
  assert q!="Z"
  i=int(h in S);used.add(q+str(i))
  w,d,q=T[ord(q)-65][3*i:][:3]
  if w=="1":S.add(h)
  else:S.discard(h)
  h+=1 if d=="R" else -1
 if expected_r is not None:
  assert not (used & set(expected_r))
 return q,h,S
assert run("A",0,[],17)==("G",5,{-1,0})
assert run("A",0,[],36758)==("G",6,set(range(-117,2)))
assert run("A",0,{3},4)==("Z",4,{0,1,3})
for p in range(1,32):
 for m in range(1,24):
  for t in (set(),{1},{1,2,4,5},{2,4,6}):
   x=-p-m;b=set(range(x,-p));a=0
   if p==1:
    while a+1 in t:a+=1
    assert run("G",0,b|t,9+a,("C0","D0","D1"))==("G",a+1,b|{-1}|(t-set(range(1,a+1))))
   else:
    assert run("G",0,b|t,(2*p+1)*m+5,("C0","D0","D1"))==("G",-m-1,t|{x-2,x-1,0})
def rec(p,m):
 if p==1:return m+1,9
 v=2;d=(2*p+1)*m+6
 for i in range(m+1):
  v,z=rec(p-1,v);d+=z
 return v,d
n=0
for p,M in ((1,15),(2,10),(3,7),(4,3)):
 for m in range(1,M+1):
  for a in range(6):
   v,d=rec(p,m);j=a+1;t={j+1,j+3}
   S=set(range(-p-m,-p))|set(range(1,a+1))|t
   assert run("G",0,S,d+a,("C0","D0","D1"))==("G",j,t|set(range(1-p-v,1-p)))
   n+=1
print(31*23*4,"exact local cases and", n,"complete recursions; blank startup and prepared gate checked")
