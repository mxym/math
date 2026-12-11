#!/usr/bin/env python3
"""Reproduce the PG(6,3) upper130 mathematical certificate (stdlib only)."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess,sys,time
assert __debug__, "Do not run with -O."
PREFIX='2026-12-11-pg63-N131-'
GROUPS={
 'foundation':[
   ('dep-complete19-verify.py',),('dep-match25-verify.py',),
   *[('dep-alien-low-verify.py',t,d,4,39) for t in ('D','G') for d in (1,2)],
   ('bad20-verify.py',),('no9-glue-verify.py',),('max46-verify.py',)],
 'h47':[
   ('h47-hill-classification-verify.py','D'),('h47-hill-classification-verify.py','G'),
   ('h47-hill-pair-bitset.py','D',0,-1),('h47-hill-pair-bitset.py','G',0,-1)],
 'h48':[
   ('h48-d1-catalog-verify.py',),('h48-d2-verify.py','D'),('h48-d2-verify.py','G'),
   ('h48-radical-rows-verify.py',)],
 'h49to53':[
   ('h46-47-with-delta20-verify.py',46),('h46-47-with-delta20-verify.py',47),
   ('h51-intact-delta-negative-verify.py',),
   ('h52-near-verify.py',6),('h52-near-verify.py',7),('h52-delta-4-8-24-verify.py',),
   ('delta-near-verify.py',3)],
 'h54to56':[
   ('hill-fourier-verify.py',),('delta-near-verify.py',1),('delta-near-verify.py',2),
   ('gamma-near-verify.py',),('h54-h55-energy-verify.py',),
   ('h56-near-verify.py',),('h56-physical-verify.py','D')],
}
p=ArgumentParser();p.add_argument('--group',choices=GROUPS,action='append');p.add_argument('--list',action='store_true');a=p.parse_args()
root=Path(__file__).resolve().parent
groups=a.group or GROUPS
for group in groups:
 for file,*args in GROUPS[group]:
  name=PREFIX+file
  cmd=[sys.executable,'-u',str(root/name),*map(str,args)]
  print(group, name, *args, flush=True)
  if not a.list:
   t=time.monotonic()
   subprocess.run(cmd,check=True)
   print('PASS',name,*args,f'{time.monotonic()-t:.1f}s',flush=True)
if not a.list:print('PG(6,3) N=131 exact verification groups passed:',','.join(groups),flush=True)
