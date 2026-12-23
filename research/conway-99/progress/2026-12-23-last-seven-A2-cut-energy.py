def mn(n,c):
 if not n:
  assert c==0
  return 0
 q,r=divmod(c,n)
 return (n-r)*q*q+r*(q+1)**2
def tab(k):
 s=2*k-10;out=[]
 for e in range(min(4*k,15)+1):
  L=mn(k,4*k-e)+mn(10-k,4*(10-k)-e)
  r=7*(40-2*e)+2*s*s-6*abs(s)-3*L
  if r>=0:out.append((e,r))
 return out
if __name__=='__main__':
 out=[tab(k)for k in range(6)]
 assert out==[[],[],[],[(11,2),(12,6)],list(zip(range(10,16),[4,14,24,22,20,18])),list(zip(range(9,16),[4,20,24,28,32,36,40]))]
 print('PASS',out)
