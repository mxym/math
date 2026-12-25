from itertools import product
def main():
 for m in range(5):
  a=[]
  for b in range(2*m*m+1):
   if 52-18*m+b<0:continue
   v=14*b+56*m-30*m*m
   if v<0 or 0<v<22 or v==24:continue
   if m==4:
    U=428-14*b
    if U<28:continue
    if b==28:
     assert U==36 and U+23+2*(-14+4)==39 and 1+60-2*b==5>3
     continue
   a.append(b)
  assert a==[list(range(1)),list(range(3)),list(range(3,9)),list(range(10,19)),list(range(21,28))][m]
  print(m,a)
 for a in range(21,28):
  assert (128-2*a)+(2*a)==16*8
  LL,LH,HH=43+a,272-2*a,68+a
  assert 2*LL+LH+2==30*12 and 2*HH+LH+12==42*10
 for alpha,b,d in product(range(21,28),range(17),range(-8,9)):
  # Each of 14(alpha-b)-130 and 14(alpha+b)-354 costs is 10 modulo 14.
  assert (14*(alpha-b)-130)%14==(14*(alpha+b)-354)%14==10
  assert (14*(alpha-b)-130>=38 and 14*(alpha+b)-354>=38)==(alpha>=20+abs(b-8))
  for ep in (-1,1):
   J=453-14*(alpha+ep*d);S=61-2*alpha+ep*(1-d)
   assert (2*S<=J-33)==(5*alpha+ep*(1+6*d)<=149)
   J=493-14*(alpha+2*ep*d);S=61-2*alpha+2*ep*(1-d)
   assert (2*S<=J-33)==(5*alpha+ep*(2+12*d)<=169)
 print('PASS actual matching-end inventories, centered 21..27, and 4/5 signed sector prices')
if __name__=='__main__':main()
