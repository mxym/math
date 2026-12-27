#!/usr/bin/env python3
"""Run: python3 -IB verify.py PATH/TO/9b38245/gram36.py"""
import importlib.util,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(sys.argv[1]);p=p/'gram36.py' if p.is_dir() else p
spec=importlib.util.spec_from_file_location('nativegram',p);src=importlib.util.module_from_spec(spec);spec.loader.exec_module(src)
cap=2442144
T=[(g,d)for g,d in src.prefix3(cap)if g[0,0]>=26];n4=n5=0
for g3,d3 in T:
 for g4,d4 in src.e4(g3,d3,cap):
  n4+=1
  for g5,d5 in src.extend5(g4,d3,d4,cap):n5+=1
assert (len(T),n4,n5)==(49,12,0)
old=2253510;new=240412276
assert 9*22*(new-1)**2<old**3<=9*22*new**2
assert 30**7>64*(new-1)
assert 9*28*(new-1)**2<(cap+1)**3
def roof(s):return (49-F(s,5))**5*((457-s)/2)**2
s6=F(47,2);s7=F(25,1)
assert F(555,2)*(s6/4)**2<4*7**4 and F(555,2)**2*(s7/5)**5<7**10
assert roof(s6)<new*33614 and roof(s7)<new*33614
print('PASS 49/12/0; D >=',new,'; upper integer determinant caps r6/r7',int(roof(s6)//33614),int(roof(s7)//33614))
