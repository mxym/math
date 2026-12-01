"""Four-clear eight-state binary machine: isolated windows, core interface tests and modular certificate."""
T='1RC1RA_1RA0RG_0RD1RH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ0LE'.split('_')
def film(l,r,q,t,goal,l1=None,r1=None,halo=0):
    a=list(l+r);h=len(l);v=[0]*len(a);cross=[[] for _ in range(len(a)+1)]
    for u in range(t):
        assert 0<=h<len(a),(u,t,h,len(a))
        v[h]+=1;b=int(a[h]);z=T[ord(q)-65][3*b:3*b+3];a[h]=z[0];d=1 if z[1]=='R' else -1;q=z[2]
        cross[h+int(d>0)].append((d,q));h+=d
        if q=='Z':assert u+1==t
    assert q==goal,(q,goal)
    if l1 is not None:assert h==len(l1) and ''.join(a)==l1+r1,(h,len(l1),''.join(a),l1+r1)
    return ''.join(a),h,v,cross

def cuts(R,n,step,dt):
 a=R(n);b=R(n+1);x,h,v,cr=film(*a);y,H,V,CR=film(*b);raw=b[0]+b[1];small=a[0]+a[1]
 for i in range(0,len(raw)-step+1):
  if (i<=len(b[0])<i+step) or (i<=H<i+step):continue
  if CR[i]!=CR[i+step] or sum(V[i:i+step])!=dt:continue
  if raw[:i]+raw[i+step:]!=small or y[:i]+y[i+step:]!=x or H-int(H>=i+step)*step!=h:continue
  return i
 raise ValueError((R.__name__,n,step,dt))
def CL(k):return '10'*(2*k-1)+'11001' if k else '1001'
def P2(k):
 l=('0' if k else '00')+CL(k);o='0'+('1100'*(k-1)+'1'*11 if k else '1'*9)+'00'
 return l,'110011','C',8*k+54 if k else 56,'E','',o
def P4(k):
 l=('00' if k else '0')+CL(k);o='0'+('100'+'1100'*(k-1)+'1'*8 if k else '1'*7)+'0'
 return l,'1111','C',8*k+19,'E','',o
def G1pair(p):
 return '00','0'+'1'*p+'011','E',2*p+10,'E','','0'+'1'*(p+4)+'0'
def G1end(p):
 return '00','0'+'1'*p+'010','E',p+6,'Z'
def G3(p):
 return '000','0'+'1'*p+'00011','E',6*p+35,'E','','0'+'1'*(p+6)+'00'
for R in [P2,P4]:
 for k in range(6):film(*R(k))
 print(R.__name__,'positive-rank four-cell pump',cuts(R,1,4,8))
for R,dt in [(G1pair,2),(G1end,1),(G3,6)]:
 for n in range(1,8):film(*R(n))
 print(R.__name__,'one-cell pump',cuts(R,2,1,dt))
# Test standard and relabelled starts independently.
def K(ds,a,b):return '0'+'1'*(2*b+1)+'00'+'1'*(2*a)+'00'+''.join('1'*(2*x)+'00' for x in ds)+'1'
def native(q,t,l='',r=''):
    L=int('0'+l,2);R=int('0'+r[::-1],2);head=0
    for tt in range(t):
        s=R&1;w,d,q=T[ord(q)-65][3*s:3*s+3];w=int(w)
        if d=='R':L=(L<<1)|w;R>>=1;head+=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1;head-=1
        if q=='Z':assert tt+1==t
    return q,L,R,head

STANDARD='0RD1RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0LE'
def swap(c):return {'A':'C','C':'A'}.get(c,c)
assert '_'.join(''.join(swap(c) for c in T[ord(swap(q))-65]) for q in 'ABCDEFGH')==STANDARD
assert sum(row[x+2]=='Z' for row in T for x in (0,3))==1
assert (5*3**21-9)//2==26150883003
assert native('C',211)[:3]==('E',0,int(K([1,1],1,0)[::-1],2))
q,L,R,h='A',0,0,0
for t in range(211):
 row=STANDARD.split('_')[ord(q)-65];w,d,q=row[(R&1)*3:(R&1)*3+3];w=int(w)
 if d=='R':L=(L<<1)|w;R>>=1;h+=1
 else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1;h-=1
assert (q,L,R)==('E',0,int(K([1,1],1,0)[::-1],2))
F43=(15*3**21-9)//2
assert F43%2==0 and (2*F43+6)%4==2
# Windows used for the parity-free backwards closing of odd gap and no-empty singleton.
assert film('1','010','F',6,'E')[:2]==('1100',-1)
def runs(v):
    return '00'.join('1'*x for x in v)
def test_orbit(raw, goal, bound=75000):
    # Raw R starts on the leading 0. Goal is (state,left_far_to_near,right_near_to_far).
    q='E';L=0;R=int(('0'+raw)[::-1],2)
    g,l,r=goal;gl=int('0'+l,2);gr=int('0'+r[::-1],2)
    for t in range(bound+1):
        if (q,L,R)==(g,gl,gr):return t
        assert q!='Z' and (q!='C' or R%2==0), (t,q,L,R,goal)
        w,d,q=T[ord(q)-65][3*(R&1):3*(R&1)+3];w=int(w)
        if d=='R':L=(L<<1)|w;R>>=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1
    raise AssertionError(('no macro endpoint',raw,goal))
def CL(j):return '10'*(2*j-1)+'11001' if j else '1001'

for j in range(4):
 for p in [2*j+3,2*j+4,2*j+8,2*j+11]:
  for d in [4,7]:
   S='101101';sq='1'*p+'0'*(4+2*j)+'1'
   test_orbit(sq+'00'+'1'*d+'00'+S,('C',CL(j),runs([p+7-2*j,d-2])+'00'+S))
   if p%2:
    test_orbit(sq+'0000'+'1'*d+'00'+S,('C',CL(j),runs([2,p+5-2*j,d-2])+'00'+S))
   test_orbit('1'*p+'0'*(5+2*j)+'1'*d+'00'+S,('E','', '0'+runs([2]*(j+1)+[p+4-2*j,d-2])+'00'+S))
   test_orbit('1'*p+'0'*(4+2*j)+'1'*d+'00'+S,('E','', '0'+runs([1]+[2]*j+[p+5-2*j,d-2])+'00'+S))
print('Blank entry and raw interfaces: R23, four-zero singleton, parity-free two-zero singleton, odd gap.')

def stable():
 # For each x>=0, U1(x)=(15*3^(x+2)−9)//2; 3^4=81≡1 mod5.
 # 318 is even, 3 is odd; unique parity-specific targets mod500 after 2 iterations.
 def U(x):return (15*pow(3,x+2,1000)-9)//2%500
 assert U(18)==3 and U(318)==3 and U(3)==318 and pow(3,20,200)==1
 # Full finite residue check: U modulo500 depends only on x modulo500.
 assert (15*(pow(3,20,1000)-1))%1000==0
 for x in range(500):
  y=x
  for _ in range(2):y=U(y)
  assert y==(318,3)[y%2]
 return 318,3
def route():
 sb=stable();K=26150883002;beta=0
 stages=[]
 for e in (4,3,2,1):
  r=K%5;mod=2*5**e
  stages.append((r,K%(5**e),beta))
  if r==3:break
  N=(sb[beta]+1-K)%mod
  K=(N+K//5+{1:-2,2:-1,4:-3}[r])%(mod//5)
  beta=(N+int(r in (1,2)))%2
 assert stages==[(2,502,0),(1,41,0),(4,9,0),(3,3,1)],stages
 print('Actual residue stages (r,K mod 625/125/25/5, final b parity):',stages)
route()
