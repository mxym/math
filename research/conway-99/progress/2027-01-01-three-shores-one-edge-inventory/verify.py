"""Run both independent complete tests with the same cloud checkout."""
import sys,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
for s in ('fourblind-verify.py','mt-replay.py'):
 subprocess.run([sys.executable,'-IB',H/s,*sys.argv[1:]],check=True)
print('PASS: in the one-edge case, no degree-four blind and no triple singleton at a matched end.')

