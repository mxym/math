#!/usr/bin/env python3
"""Replay the exact finite checks accompanying the N=128 cap exclusion."""
import argparse
import pathlib
import subprocess
import sys

BASE='2026-12-11-pg63-'
HERE=pathlib.Path(__file__).resolve().parent
new={
 'foundation': [('bad20-verify.py',f'G{i}') for i in range(2,9)]+[
   ('J9-quotient-verify.py',), ('J9-twoH47-K19-verify.py',),
   ('J9-twoH47-K18-verify.py',), ('J9-one-H47-coupled-verify.py','--memfd')],
 'low': [('Gamma20-H46-verify.py','--memfd','G'), ('K19-H46-verify.py','--memfd','D'),
         ('K19-H46-verify.py','--memfd','G'),('Delta19-H45-verify.py','--memfd','D'),
         ('Gamma-four-match37-verify.py',), ('Delta-match27-verify.py',),
         ('Gamma-match27-verify.py',)],
 'high': [('delta-high-verify.py',str(r),str(s))
          for r,s in ((1,4),(2,4),(4,6),(3,7),(2,8),(1,9),(0,10))],
}
old={
 'foundation': [('N130-bad20-verify.py',),('N131-dep-complete19-verify.py',),
                ('N129-no9-glue-verify.py',)],
 'low': [('N130-h46-special-verify.py','--memfd'),('N129-h46-balanced-verify.py','--memfd'),
         ('N129-h48-pair-k19-verify.py',),('N131-h47-hill-classification-verify.py','D'),
         ('N131-h47-hill-classification-verify.py','G'),('N130-h47-with-gamma20-verify.py','G'),
         ('N129-gamma-match26-verify.py',),('N131-dep-match25-verify.py',),
         ('N130-four-delta-hill-match37-verify.py',)],
 'high': [('N130-h44-with-delta20-verify.py','44'),('N130-h45-with-delta20-verify.py','45'),
          ('N131-h46-47-with-delta20-verify.py','46'),('N131-h46-47-with-delta20-verify.py','47'),
          ('N131-h51-intact-delta-negative-verify.py','5','5','22')],
}
a=argparse.ArgumentParser(description=__doc__)
a.add_argument('--group',choices=list(new))
a.add_argument('--with-pinned-legacy',action='store_true')
a.add_argument('--list',action='store_true')
args=a.parse_args()
assert __debug__, 'Do not run with -O'
for group in ([args.group] if args.group else new):
 for group_arg in ((old[group] if args.with_pinned_legacy else []) + [('N128-'+x,*v) for x,*v in new[group]]):
  file,*params=group_arg
  cmd=[sys.executable,'-u',str(HERE/(BASE+file)),*params]
  print(' '.join(cmd),flush=True)
  if not args.list:subprocess.run(cmd,check=True)
