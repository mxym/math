from itertools import product
for m in [1,2]:
 for k in [1,3,5]:
  poss={x.count(1) for x in product((-1,0,1),repeat=6) if all(x[i]+x[(i+1)%6]==(-m if i in (0,k) else 0) for i in range(6))}
  want={2} if m==2 else {1} if k==3 else {0,2}
  assert poss==want
assert [c for c in range(4) if 6+24-4*c<=18]==[3]
assert all((6+s)//2<=4 for s in range(4)) and (6+4)//2==5
assert 6*(24*839//12)==10068
print("PASS: six local signed sequences, three opposite caps forced, cap-link and global normalization.")
