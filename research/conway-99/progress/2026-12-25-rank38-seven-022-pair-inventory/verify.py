from math import comb
U=466; N=384
def convex(n):q,r=divmod(n,U);return U*q*(q-1)+2*q*r
def possible(m,F):
 q=comb(m,2);b=(11*m+q)//7
 neg=min(q-F,F+(3*m)//2+b,(q+b)//2)
 return convex(F)<=20*neg
def main():
 assert [m for m in range(-8,9)if m%7==1]==[-6,1,8]
 assert max((62+2*a)//(a+6)for a in range(9))==10
 assert all((62+2*a)//(a+6)<=10 for a in range(9))
 lim=[0]
 for m in range(1,N+1):
  # Direct integer loop; no convexity or monotonicity of the test is needed.
  lim.append(max(e for e in range(comb(m,2)+1)if possible(m,e)))
 g=[0]
 for n in range(1,N+1):g.append(max(g[n-m]+lim[m]for m in range(1,n+1)))
 assert max(g)==18872 and g[N]==18872 and lim[N]==16416
 t=4*max(g)//3
 for cutoff,cap,want in [(6,75480,20844),(7,50270,46054),(8,35920,60404)]:
  dp=[0]*(t+1)
  for c in range(1,t+1):dp[c]=max([dp[c-1]]+[dp[c-comb(s,3)]+10*s for s in range(cutoff,9)if comb(s,3)<=c])
  assert dp[-1]==cap and 96324-cap==want
  print('s at least',cutoff,'337-incidences at most',cap,'distinct 337s outside',want)
 print('PASS 384 projective class sizes; class size 384 gives 16416, arbitrary partition at most 18872 usable 022 pairs; signing triples <=',4*max(g)//3)
if __name__=='__main__':main()
