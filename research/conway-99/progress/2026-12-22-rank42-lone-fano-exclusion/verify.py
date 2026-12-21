#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
from subprocess import run
import sys
up=Path(__file__).resolve().parent.parent/'2026-12-22-rank42-lone-fano-M51-exclusion'
run([sys.executable,str(up/'verify.py')],check=True)
for M,e,expected,upper in ((50,92,53,F(2822133200,19387449)),(51,99,60,F(170126699,1554857))):
    m=M-2
    def bound(s):
        return 36*s if s<=4 else (144+(m-24)*(s-4) if s<=8 else F((m+12)*s,2))
    from math import ceil
    E=min(max(0,e-3*(a+b),ceil(F(m*(a+b)-bound(a)-bound(b),4)))
          for a in range(29) for b in range(29) if 3*(a+b)<=2*m)
    assert E==expected and 2*m+E>upper
    print(f'M={M}: e_R >= {E}; actual demand {2*m+E} > raw upper {upper}.')
print('PASS: both remaining M cases excluded, with exactly one Fano line.')
