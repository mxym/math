from rational import tariff,F,frac
import math
def tariffpoly(data,lo,hi,scale=10**7):
 loT=tariff(data,lo);hiT=tariff(data,hi)
 vals={t:F(math.ceil(v*scale),scale)for t,v in loT.items() if t!='d'}
 y,z=[F(math.ceil(w['d']*scale),scale)for w in (loT,hiT)]
 slope=(z-y)/(hi-lo) if hi!=lo else F(0)
 out={'N2':slope,'N':y-slope*lo}
 for t in (0,1,2,3,4,7):
  g=vals[str(t)+'g'];out['a'+str(t)]=2*g
  if t in (3,4):out['c'+str(t)]=2*(vals[str(t)+'s']-g)
 return out
