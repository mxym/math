from math import comb
assert __debug__
N,n=4096,77
C0=(n-1)**4-160*(n-1)**2+2304
assert C0==32440320 and C0==330*24*N
for W in range(-11,14,4):
 z=W-1;sig=1-2*(comb((n-W)//2,2)%2)
 assert z**4==(112+48*sig)*z*z-1152-1152*sig
 print("PALETTE",W,z,sig)
assert (3*n-2,3*n*n-2*n,12*n-16)==(229,17633,908)
assert (3*n*n-2*n)+6*n+1==18096
assert (12*n-16)+12==4*(3*n-2)+4==920
assert 112*(n+1)-1152-18096==-438*24
assert 224-920==-29*24 and 48*(n+1)-1152==108*24
assert 96==4*24
for r in (8,10):
 d=1<<(r//2);p=(d*d+d)//2
 for f0 in (0,1):
  lower=(83,79)[f0]; upper=416+4*p-8*f0
  assert d*lower>upper
  print("RANK_EXCLUSION",r,f0,d*lower,upper,d*lower-upper)
assert (comb(n,2),77)==(2926,77)
assert 108*16+2926-77==4577
p=2080
for sig in (1,-1):
 left=4577-16*24-27*sig
 assert left%2==0 and left//2>p
 pair=(4577-464-27*sig)//2+int(sig==1)
 assert pair==({1:2044,-1:2070}[sig])
 print("CENTER_AND_PAIR_COUNTS",sig,left//2,p,pair)
print("ALL_EXACT_ARITHMETIC_OK")
