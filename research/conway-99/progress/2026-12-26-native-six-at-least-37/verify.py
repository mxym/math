for e,T,want in [(112,10,2),(113,11,1)]:
 for J in range(11):
  cross=40-2*J;inside=e-56-cross
  degree=cross+2*inside
  assert degree==2*e-152+2*J
  assert degree-(70+3*(T-10))==want+2*J
 print('36-site native pair',e,T,'strict',want)
print('PASS: no 36-site six-direction space contains a native difference')
