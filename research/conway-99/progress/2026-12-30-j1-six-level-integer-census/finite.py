from fractions import Fraction as Q
from pathlib import Path
import math,json
P=Path(__file__).resolve().parent
def replay(plane_records, residue):
 loG,hiG=1094,1104;dim=('o','g','N','N2','h','s','e','m','b','L','Z','C','S0','F')
 allplanes={n:{k:Q(c)for k,c in a.items()}for n,a,_ in plane_records}
 planes={n:a for n,a in allplanes.items() if not n.startswith('j1proof.')}
 def evald(u,d):return sum(v*d.get(i,0)for i,v in u.items())
 def bnds(k,VV):
  ll,hh=0,10**9;left=set(k0 for k0 in dim if k0 not in VV and k0!=k)
  for plane in planes.values():
   a=plane.get(k)
   if not a or any(j in plane for j in left):continue
   c=evald(plane,VV)
   if a>0:ll=max(ll,math.ceil(-c/a))
   else:hh=min(hh,math.floor(-c/a))
  assert hh<10**9  # every finite upper limit comes from a certified supporting plane
  return ll,hh
 def ok(VV):
  return all(evald(plane,VV)>=0 for plane in planes.values()if all(k in VV for k in plane))
 def addbase(VV,**z):return dict(VV,**z)
 kept=[];ns=0
 for gg in range(loG,hiG+1,2):
  V0=dict(o=1,g=gg,C=253,S0=0,F=0);hl,hu=bnds('h',V0);h0,h1=max(362,hl),hu
  assert h1-h0<=15
  ng=0
  for h in range(h0,h1+1):
   for n in range((5174-gg)//2,(7080+gg)//4+1):
    V1=dict(V0,h=h,N=n,N2=n*n)
    if not ok(V1):continue
    sl,su=bnds('s',V1);el,eu=bnds('e',V1)
    assert su-sl<=200 and eu-el<=200
    for s in range(sl,su+1):
     V2=dict(V1,s=s);ml,mu=bnds('m',V2);bl,bu=bnds('b',V2)
     if not ok(V2):continue
     for e in range(el,eu+1):
      for m in range(ml,mu+1):
       d=-7686*25+gg+33*n+49*h-49*253+13*m-3*s-27*e
       b0=(-d*pow(12,-1,25))%25;l0=(d+12*b0)//25
       y0=9905795+591*m+180*b0-655*l0-1413*e+5739*(n-2042)+943*(gg-1092)-981*(s-180)+9751*(h-362)
       if y0%28:continue
       off=b0+25*((y0//28)%7)
       for b in range(bl+(off-bl)%175,bu+1,175):
        l=(d+12*b)//25;z=(y0-3360*((b-b0)//25))//196
        assert 196*z==9905795+591*m+180*b-655*l-1413*e+5739*(n-2042)+943*(gg-1092)-981*(s-180)+9751*(h-362)
        U=dict(V2,e=e,m=m,b=b,L=l,Z=z)
        if ok(U):kept.append(U);ng+=1
     ns+=1
  print('G',gg,'h',h0,h1,'kept',ng,'S-bins',ns,'first',kept[-1]if ng else None,flush=True)
 assert len(kept)==87
 # The independent marked-atom identity is established by verify.py before entering this sieve.
 cut=[v for v in kept if not(v['g']//2+4*v['e']+v['m']+3*v['b'])%7]
 assert len(cut)==15
 cut=[v for v in cut if all(evald(a,v)>=0 for a in allplanes.values())]
 expected=[(1100,2041,362,177,5,340,30296,9958,46098),(1102,2041,363,177,1,352,30276,9961,46194),(1104,2040,362,175,1,332,30308,9963,46097)]
 assert [tuple(v[k]for k in ('g','N','h','s','e','m','b','L','Z'))for v in cut]==expected
 return expected
