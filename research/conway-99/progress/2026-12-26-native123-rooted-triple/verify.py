import itertools as it,collections as co,math
R=[53,77,83,106,154,166,169,212]
N=[a<<8 for a in R]+[sum(1<<i for i,r in enumerate(R)if r>>j&1)for j in range(8)]
def bits(x):return (i for i in range(16) if x>>i&1)
def edge(s):return sum((n&s).bit_count()for i,n in enumerate(N)if s>>i&1)//2
def matset(s,m):return edge(s)<=m and all((N[i]&s).bit_count()<=1 for i in bits(s))
def deficiency(S):
 return sum((N[i]&N[j]).bit_count()==1 for i,j in it.combinations(bits(S),2))
def run(p,miss,Fpos,Fneg):
 Q=N[p]^(1<<miss)
 P0=[s for s in range(1<<16) if s>>p&1 and not s&Q and s.bit_count()<=6 and matset(s,1)]
 M0=[s for s in range(1<<16) if not s>>p&1 and s&Q==Q and matset(s,2)]
 S=set();mx=0; ct=0
 for P in P0:
  for M in M0:
   if P&M:continue
   A=P&Fpos; B=M&Fneg; C=M&Fpos; D=P&Fneg
   a,b,c,d=[x.bit_count()for x in (A,B,C,D)]
   t=a+b-c-d
   if t not in [-7,0,7]:continue
   if t==7 and not d:continue # no adverse positive double: 125 or 224
   if t==-7 and not a:continue # after reversing F, same test
   mn=17-M.bit_count();pn=6-P.bit_count()
   for X in (A,D,C,B):
    sz=X.bit_count()
    if not sz:continue
    positive=bool(X&P)
    eopp=sum((N[i]&(M if positive else P)).bit_count()for i in bits(X))
    esame=sum((N[i]&(P if positive else M)).bit_count()for i in bits(X))
    need=(6 if positive else 2)*sz+esame-eopp
    available=mn if positive else pn
    if need>available+min(available,deficiency(X)):break
    if any((N[i]&(M if positive else P)).bit_count()>(7 if positive else 3)for i in bits(X)):break
   else:
    if t==7 and c:continue # h-f has a negative double, impossible separately
    if t==-7 and b:continue
    ct+=1; S.add((t,a,b,c,d)); mx=max(mx,sum(math.comb((N[i]&M).bit_count(),3)for i in bits(A)))
 assert S<={(7,2,6,0,1),(7,3,5,0,1),(7,4,4,0,1)}
 assert mx<=8
 return ct,mx
if __name__=='__main__':
 rs=[run(p,i,(255 if p<8 else 65280),(65280 if p<8 else 255))for p in range(16)for i in bits(N[p])]
 print('PASS',len(rs),'rooted triples,',sum(x for x,y in rs),'necessary restrictions, maximum shared rooted triples per separating +7 pair',max(y for x,y in rs))
