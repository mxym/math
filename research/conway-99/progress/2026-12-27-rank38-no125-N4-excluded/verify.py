"""Recheck the original 221-column inventory tariff before the small terminal contradiction."""
from pathlib import Path
import subprocess,hashlib,sys
six=Path(sys.argv[1])
assert hashlib.sha256(six.read_bytes()).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
v=subprocess.run([sys.executable,'-B',str(six),*sys.argv[2:]],text=True,capture_output=True,check=True)
assert 'PASS upperAcross 657641 33 58' in v.stdout.splitlines()
n,d,l=4,388,3
upper=1694*d+700*l-657641
lower=n+n*(3+3)
assert upper==1731 and upper//82==21 and lower==28 and 82*lower>upper
print('PASS original 221 columns. N4 last cell: U <=',upper//82,'and U >=',lower,'.')
