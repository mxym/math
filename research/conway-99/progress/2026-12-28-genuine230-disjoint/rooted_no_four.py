#!/usr/bin/env python3
from itertools import combinations,product
def main():
 C=(1,2);roots=(0,1)
 signs=(-1,0,1)
 # All possibilities at any other positive t, with x adjacent to it.
 case={}
 for w in (0,-1):
  rows=[]
  for fx,gx in product(signs,repeat=2):
   if fx+gx!=-2-w:continue
   for ft,gt in product(signs,repeat=2):
    if fx==ft==-1 or gx==gt==-1:continue
    for nadj in (0,1,2):
     if ft+gt==-nadj-1:rows.append((fx,gx,ft,gt,nadj))
  case[w]=rows
 assert case[0]==[] and sorted(case[-1])==[(-1,0,0,-1,0),(0,-1,-1,0,0)]
 neigh=[set(s) for s in combinations(range(6),4)]
 assert min(len(x&y) for x in neigh for y in neigh)==2
 out=[]
 for j in range(3):
  for z in range(6,13):
   for i3,i4 in product(range(7),range(3)):
    i0=6-3*j-z-i3-3*i4
    if i0<0:continue
    i2=32+2*j-(26-i0)-2*i3-3*i4;i1=26-i0-i2-i3-i4
    if min(i1,i2)>=0:out.append((j,z,i0,i1,i2,i3,i4))
 assert out==[(0,6,0,20,6,0,0)]
 print('PASS both common-neighbour signs, all residual positive signs, 225 four-set comparisons; sole zero-case profile',out[0])
if __name__=='__main__':main()

