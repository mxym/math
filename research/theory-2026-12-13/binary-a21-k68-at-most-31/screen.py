"""Large contact count in the four-pair, column-energy-68 case."""
assert __debug__
def pos(a):return max(0,a)
def fits(d,e,n,r):
    return r>=0 and abs(d)<=n*e and d*d<=e*r

def branches(E):
    q=2*E
    for h in range(0,37,2):
        w=36-h
        for f in range(w//5+1):
            for j in range(4*f,w-f+1):
                for i in range(w-f-j+1):
                    for k in range(w-f-j-i+1):
                        t=w-f-j-i-k
                        b=3*i+2*j+k-f
                        e=96-3*b-h-q
                        if b%2 or e<0:continue
                        N=j+2*k-4*f
                        P=42+3*b+3*h
                        H=5*h
                        L=i*min(15,(28+e)//4)+j*min(10,(22+e)//4)
                        for l in range(N%2,min(N,3*t)+1,2):
                            def bound(d):
                                if d>e:return 0
                                if d*d<=e:return k
                                return min(k,20*e//(d*d-e))
                            G=L+4*k+bound(4)+min(N-l,bound(8))
                            C=min(3*t,t+2*l//3)
                            if E<=33:C=min(C,(3*t+5*l)//6)
                            C=min(C,(3*t+4*l)//5)
                            if H+G+C<P:continue
                            for A in range(max(0,P-G-C),H+1):
                                for y in range(q+1):
                                    DH=20*h-4*A-2*y
                                    if A>9*h//2 and y<(h-2-min(10,h//2-1))*(1+(e==0)):continue
                                    if not fits(DH,e,h,h*(h+4)-8*pos(2*A-P)-8*pos(y-E)):continue
                                    if not fits(2*e-DH,e,w,w*(w-16)+12*b-8*pos(P-2*A)-8*pos(E-y)):continue
                                    for x in range(max(0,P-A-G),min(C,P-A)+1):
                                        B=P-A-x
                                        for u in range(q-y+1):
                                            R=q-y-u
                                            DT=10*t-4*x-2*u
                                            if not fits(DT,e,t,t*(t-16)+12*l-8*pos(u-E)):continue
                                            m=w-t
                                            if not fits(2*e-DH-DT,e,m,m*(m+20)-12*(j+2*k+4*f-l)-8*pos(2*B-P)-8*pos(R-E)):continue
                                            yield h,i,j,k,t,f,e,q,l,A,y,x,u,B,R


def gates(R,E):
 h,i,j,k,t,f,e,q,l,A,y,x,u,B,S=R
 # Activated separately for all candidates
 MF=(3*t-l)//(6 if E<=33 else 5)
 Delta=l+MF-x
 assert Delta>=0
 G=0
 if not j:
  L=i*min(15,(28+e)//4)
  M=min(6,(16+e)//4)
  G=max(0,B-L-3*k-(M-3)*(2*k-l))
 a=max(0,A-9*h//2)
 clean=h-y//(2 if e==0 else 1)
 hgate=(a<3 or clean<=h//2-a+1)
 # G <= n4 + 2 n5, n5=0 if e<4, 2 n4+n5 <= 3 Delta.
 coarse=G<=3*Delta*(1 if e<4 else 2)
 weighted=(2*G<=3*Delta if e<4 else True)
 phase=(2*G<=9*Delta if e==4 else True)
 return (MF,Delta,G,a,clean), (coarse,weighted,phase,hgate)

def run():
 print('E start coarse weighted phase H10 aloneC aloneW aloneP aloneH')
 with open('rows.txt','w') as file:
  print('E h i j k t f e q l A y x u B R MF Delta G a clean C W P H',file=file)
  for E in range(48,31,-1):
   rows=list(branches(E));counts=[0]*8
   for R in rows:
    aux,g=gates(R,E)
    print(E,*R,*aux,*map(int,g),file=file)
    for i in range(4):
     counts[i]+=all(g[:i+1])
     counts[i+4]+=g[i]
   print(E,len(rows),*counts)
   assert not counts[3]
 for E in [31]:
  rows=list(branches(E));left=[R for R in rows if all(gates(R,E)[1])]
  print('control',E,len(rows),len(left))
  assert left
  print('control tuple',*left[0])
 print('VERIFIED')
if __name__=='__main__':run()
