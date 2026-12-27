# Extra finite arithmetic for the different-square addendum; the bipyramid obstruction is checked above.
from itertools import product
def check_distinct_clean():
 # (is positive edge, dirty witnesses, clean witnesses): edges have exactly one negative cap;
 # nonedges have at most two negative common neighbors.
 for ep in range(2):
  for d,c in product(range(3), repeat=2):
   if (ep and d+c!=1) or (not ep and d+c>2):continue
   b=int(not ep and d+c==2 and c>0)
   z=int(not ep and d+c==0)
   assert c-int(d==0)==b-z
 for a in range(3):
  for h in range((a+3)//2+1):
   for o in range(0,22,2):
    for z in range(22):
     b=a+h+o//2+z
     if a and b<2:continue # distinct partners for endpoints of a positive edge
     if h and o<2:continue # >=4 odd-degree sites in O
     if (a,h) in [(0,0),(0,1)] and o<4:continue # bipyramid or four-point center
     if not h and o==2:continue # simple even graph cannot have two edges
     assert b>=2+h
     if a and b==2:assert h==o==0
 assert (2*15029+4157)//4158==8
 print('PASS clean-pair vertex accounting, equality filters, minimum eight fields at one signed square')
check_distinct_clean()
