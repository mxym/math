from itertools import product
# In a binary adjacency-kernel support every neighbor of a fixed member needs another witness.
assert min(n for n in range(1,100,2) if 2*(n-1)>=14)==9
assert (99*23-9)//16==141 and 99*23-16*141==21
assert [n for n in range(1,100,2)if 2*(n-1)>=14 and n<=21]==[9,11,13,15,17,19,21]
print('PASS odd parity support at least 9; D<=141, with D=141 requiring total deficit 21.')

