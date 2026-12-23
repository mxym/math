"""Exact batch for the complete M48/Y8 t=0 W=524,526,528 layers.
Place W524-E280.prices, W526-E276.prices, W528-E290.prices next to this script.
Usage: python verify.py /path/to/published/W522/verify.py
"""
from pathlib import Path
import sys, hashlib
u=Path(sys.argv[1]).resolve();assert hashlib.sha256(u.read_bytes()).hexdigest()=='09b5b388bd1b6e0db4d1a725ce9d71ec5e147d6213965b07f5834a79f591abe1'
D=Path(__file__).resolve().parent
# Reuse the exact public original mother. Only change the repetition/check scope, not any price or case generation.
s=u.read_text();s=s.replace("if w==522:assert (n,tot,bad)==(43,1340,[(282,898),(284,900),(286,902),(288,903),(288,904)])","assert (n,tot,len(bad))==COUNTS[w]")
s=s.replace("if w==522:assert rest==[]","assert not rest")
sc={'__file__':str(u),'__name__':'batch','COUNTS':{524:(46,1491,43),526:(48,1650,65),528:(50,1817,93)}}
exec(s,sc)
rows=sc['unpack'](sc['OCTROWS']);nt=sc['setenv']()
prices=[sc['price'](nt,(D/f'W{w}-E{e}.prices').read_text().strip(),e,rows)for w,e in [(524,280),(526,276),(528,290)]]
sc['olddomain']([524,526,528],prices)
print('VERIFIED three complete adjacent layers',flush=True)
