from fractions import Fraction as F
TY=((14,14,0),(0,4,0),(0,4,2),(1,1,3),(2,2,2),(4,4,0),(4,4,2))
for lab,den,Cc,Uu,nums in [('A',153707,21344499,156816,(276573,276573,4674600,F(4820200,13))),('B',32575603,4950567171,19924344,(57688917,57688917,1116487400,433818000))]:
 w=[F(i,den) for i in nums]
 for j,(k,t,u) in enumerate(TY):
  p=F(9*t+18*u-56,70);q=F(11,120)*(t-F(196,99)-F(10,9)*p)
  ker=(42 if j==0 else -int(k==4),(21 if j==0 else int(k==4))-F(7,33)-F(40,39)*p-F(1080,319)*q,(54*q*q-1)/53,p if lab=='A' else p*q)
  f=sum(z*x for z,x in zip(ker,w));target=F(Cc,den)-1 if j==0 else -1+F(Uu,den)*int(k==1)
  assert f==target and min(w)>=0
 print(lab,'seven rational coefficient checks passed')

