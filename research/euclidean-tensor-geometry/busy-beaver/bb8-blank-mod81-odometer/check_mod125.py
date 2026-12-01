#!/usr/bin/env python3
"""Small arithmetic audit; see mod125.md for the proof that these inputs apply."""
def u1(x):return (5*3**(x+3)-9)//2
for z in range(80):
    y=u1(z)
    assert y%20==(3 if y%2 else 18)
    # Work modulo 250 before exact division by two.
    b=((5*pow(3,y+3,250)-9)%250)//2
    assert b==(68 if y%2 else 3)
k=4;seen=[]
for i in range(100):
    seen.append(k)
    r=i//2
    assert k==((63-2*pow(4,r,125)) if i%2 else (3+pow(4,r,125)))%125
    k=((4 if i%2 else 69)-2*k)%125
assert k==4 and len(set(seen))==100
print('i=0: k=4; period of the rank modulo 125 on this orbit: 100')
for m,i in [(5,3),(25,19),(125,99)]:
    assert next(j for j,k in enumerate(seen) if k%m==0)==i
    print(f'first index with {m} | k_i: {i}')
