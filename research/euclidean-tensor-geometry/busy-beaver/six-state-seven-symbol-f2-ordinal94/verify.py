T="5LF6LB1RZ1LA4LB5LA2RA_2LE3RB1LD5RC6LF5RB2RA_3RB1LB6LC2RC4LC1LE2RC_3RB3RE6LC2RC---3RD---_5RB3RE1RB0LA6LA5LE4LC_5RB5RB5LE1LF6RC5LF---".split('_')

def film(l,r,q,t,g,lo,ro):
 a=list(l+r);h=len(l);c=[[] for _ in range(len(a)+1)];v=[0]*len(a);seen=set()
 for i in range(t):
  assert 0<=h<len(a),(l,r,q,i,h,t)
  b=int(a[h]);z=T[ord(q)-65][3*b:3*b+3];seen.add((q,b));assert z!='---' and (q,b)!=('F',2) and z[0]!='0',(q,b,t)
  v[h]+=1;a[h]=z[0];d=1 if z[1]=='R' else -1;q=z[2];c[h+(d==1)].append((d,q));h+=d
 assert q==g and h==len(lo) and ''.join(a)==lo+ro,(q,g,h,len(lo),''.join(a),lo+ro)
 return ''.join(a),h,v,c
def strip(a,b,d):
 x,h,v,c=film(*a);y,H,V,C=film(*b);raw=b[0]+b[1];sm=a[0]+a[1]
 return [i for i in range(len(raw)) if C[i]==C[i+1] and V[i]==d and i not in (H,len(b[0])) and raw[:i]+raw[i+1:]==sm and y[:i]+y[i+1:]==x and H-int(H>i)==h]
def U(s,k,z):
 return '0','0'+'5'*s+'1'+'6'*k+z,'E',2*s+4*k+5,'E','','0'+'5'*s+'1'+'6'*(k-1)+'11'+('6' if z=='1' else '4')
def V(s):
 return '0','0'+'5'*s+'1611','E',2*s+27,'E','','0'+'5'*(s-1)+'166641'
for z in '14':
 for s in range(4):
  for k in range(2,8):film(*U(s,k,z))
 for s in (0,1,2):assert strip(U(s,4,z),U(s,5,z),4)
 for k in (2,3,4,5):assert strip(U(1,k,z),U(2,k,z),2)
 a=strip(U(1,5,z),U(2,5,z),2);b=strip(U(2,4,z),U(2,5,z),4)
 assert any(i!=j for i in a for j in b)
 print('U two independent cuts',z,a,b)
for s in range(1,7):film(*V(s))
assert strip(V(2),V(3),2); print('V cut',strip(V(2),V(3),2))
film('0','01611','E',31,'A','3222','41')

film('0'*28+'3222','4','A',1365,'A','5'+'3'*31+'2','')
def Rip(k):return '3'+'2'*(k-1),'2','B',2*k+1,'B','2'*(k-1),'21'
for k in range(1,12):film(*Rip(k))
assert strip(Rip(5),Rip(6),2);print('3-to-1 shift strip',strip(Rip(5),Rip(6),2))
def small(s,k,m,z,lim=100000):
 L=2*m+1;Z='05252';oldl='5'*s+'3'*L+'2'*k;oldr=z+Z
 q='A';A=list(map(int,oldl));R=list(map(int,oldr[::-1]));x=hi=0
 b='6' if z=='1' else '4'
 if s==0 and k>=2:Q,l,r='A','3'+'2'*(k-1),'1'*(L+1)+b+Z
 elif k==1 and z=='4':Q,l,r='A','5'*(s+1)+'3'*(L+2)+'2',Z
 elif not s:Q,l,r='A','3'*(L+2)+'2',Z
 elif k>=2:Q,l,r='E','','0'+'5'*(s-1)+'1'+'6'*(k-1)+'1'*(L+1)+b+Z
 elif s==1:Q,l,r='A','3'+'2'*(L+2),'4'+Z
 else:Q,l,r='E','','0'+'5'*(s-2)+'1'+'6'*(L+2)+'4'+Z
 for t in range(lim):
  if q==Q and ''.join(map(str,A)).lstrip('0')==l and ''.join(map(str,R[::-1])).rstrip('0')==r:
   assert hi<=0,(s,k,m,z,hi)
   return
  v=R.pop() if R else 0;zz=T[ord(q)-65][3*v:3*v+3];assert (q,v)!=('F',2) and zz!='---' and zz[0]!='0'
  hi=max(hi,x);w,d,q=zz
  if d=='R':A.append(int(w));x+=1
  else:R.extend([int(w),A.pop() if A else 0]);x-=1
  assert q!='Z'
 raise ValueError((s,k,m,z,Q,l,r))
for s in range(5):
 for k in range(1,8):
  for m in range(8):
   for z in '14':small(s,k,m,z)
print('560 canonical-controller intermediate interfaces, F2/zero-write/read-past-Z guards passed.')

def boot(T,tq):
 a={};h=0;q='A';uses=[]
 for t in range(max(tq)):
  v=a.get(h,0);w,d,q1=T[ord(q)-65][3*v:3*v+3]
  if q=='F' and v==2:uses.append(t+1)
  if int(w):a[h]=int(w)
  else:a.pop(h,None)
  h+=1 if d=='R' else -1;q=q1
  assert q!='Z'
  if t+1 in tq:
   first=min(a);last=max(a)
   assert q=='E' and h+1==first
   got=''.join(str(a.get(j,0)) for j in range(first,last+1));assert got==tq[t+1],(t+1,got)
 return uses
old=T.copy();old[5]=old[5][:6]+'4RF'+old[5][9:]
assert sum(x!=y for x,y in zip(''.join(T),''.join(old)))==3
assert boot(T,{5997:'5'*93+'1'+'6'*11+'45111150252',39322:'1611'+'6141'*93+'61'*9+'45111150252'})==[2241]
print('Old and new blank pivots:',boot(old,{4178:'5'*74+'1'+'6'*13+'42252'}),[2241])

# Separate blank-to-program check, not a simulation over an unbounded clearing.
q='A'; h=0; cells={}; uses=[]
for tick in range(1,40719):
 b=cells.get(h,0);z=T[ord(q)-65][3*b:3*b+3];assert z!='---'
 if (q,b)==('F',2):uses.append(tick)
 w,d,q=z
 if int(w):cells[h]=int(w)
 else:cells.pop(h,None)
 h+=1 if d=='R' else -1
assert uses==[2241] and q=='A'
l=''.join(str(cells.get(i,0)) for i in range(min(cells),h));r=''.join(str(cells.get(i,0)) for i in range(h,max(cells)+1))
assert l=='5'+'3'*31+'2' and r=='1'+'6141'*93+'61'*9+'45111150252'
# Opaque suffix is irrelevant: only the current 5 and the 2 immediately left are read at the end.
assert T[0][15:18]=='5LA' and T[0][6:9]=='1RZ'
print('Exact whole program from blank at 40718 and two-transition explicit halt: OK')
