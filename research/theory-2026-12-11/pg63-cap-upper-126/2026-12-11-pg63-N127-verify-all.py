#!/usr/bin/env python3
"""Replay new exact finite checks for excluding a 127-cap in PG(6,3)."""
import argparse
import pathlib
import subprocess
import sys
base=pathlib.Path(__file__).resolve().parent
p='2026-12-11-pg63-'
new={
 'foundation': [('bad20-verify.py',f'G{i}') for i in range(2,9)]+[
 ('J10-H46-pair-verify.py','--memfd'),
 ('J9-H47-pair-K19-verify.py',),
 ('J9-H46-pair-K19-verify.py','--memfd',*map(str,range(0,12))),
 ('J9-H46-pair-K19-verify.py','--memfd',*map(str,range(12,23))),
 ('J9-H46-pair-K19-verify.py','--memfd',*map(str,range(23,34)))],
 'low':[('Gamma19-H45-verify.py','--memfd','G'),('H48-pair-K19-2525-verify.py',),
 ('Delta-four-match38-verify.py',),('Gamma-four-match38-verify.py',)],
 'high':[('high-small-verify.py',str(r),str(s)) for r,s in
 [(0,s) for s in range(5,12)]+[(1,4),(2,4),(3,4),(4,4),(1,10),(2,9),(3,8)]]
 +[('high-r4-native-verify.py','--memfd','4','7')],
}
extra={'foundation':[],'low':[],'high':[
 ('N128-delta-negative-r5-verify.py','5','5','22'),
 ('N128-delta-negative-r5-verify.py','5','6','23')]}
q=argparse.ArgumentParser(description=__doc__)
q.add_argument('--group',choices=list(new))
q.add_argument('--list',action='store_true')
a=q.parse_args()
assert __debug__, 'Do not run with -O'
for g in ([a.group] if a.group else new):
 for n,*args in [('N127-'+n,*args) for n,*args in new[g]]+extra[g]:
  cmd=[sys.executable,'-u',str(base/(p+n)),*args]
  print(' '.join(cmd),flush=True)
  if not a.list:subprocess.run(cmd,check=True)
