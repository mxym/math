from math import comb
C=lambda m:m*(m-1)//2
def kmins(m):
 out=[]
 for k in range(15):
  if not m and not k:out.append(k);continue
  if not k or not m or k>4*m:continue
  q,r=divmod(4*m,k)
  if q<1 or (k-r)*C(q)+r*C(q+1)>C(m):continue
  if q+(r>0)>min(4,(k-1)//3):continue
  if 6*m>C(k)-max(0,k-7):continue
  out.append(k)
 return out
C=lambda m:m*(m-1)//2
def params():
 for L in range(1,28,2):
  for K in range(-495,892):
   if K%4==3 and 7*K+L*L>=18*L and 11*K>=L*L and (6237-18*K+L*L)*24>=8064*17:yield L,K
def cases(L,K):
 H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 for m in range(13):
  for d in range(min(kmins(m)),15):
   for e in (1,-1):
    q=9-d;z=(56-9*m)*24+9*m*m;u=e*((63-18*q)*24-504*m)+24*L;w=11*e*q-L
    if 2*u*u<=H*z and 2*w*w<=42*J:yield (m,d,e),(1,m,m*m,e,e*m,q*q,e*q,m*q,q)
def t(L,K):return [99,272,816,L,0,(7*K+L*L)//2,9*L,0,K]
