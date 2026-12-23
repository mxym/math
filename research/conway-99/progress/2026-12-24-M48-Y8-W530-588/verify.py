"""Exact batch for the complete M48/Y8 t=0 W=530,588 layers.
Place the five listed frozen price files next to this script.
Usage: python verify.py /path/to/published/W522/verify.py
"""
from pathlib import Path
import sys, hashlib
u=Path(sys.argv[1]).resolve();assert hashlib.sha256(u.read_bytes()).hexdigest()=='09b5b388bd1b6e0db4d1a725ce9d71ec5e147d6213965b07f5834a79f591abe1'
D=Path(__file__).resolve().parent
# Reuse the exact public original mother. Only change the repetition/check scope, not any price or case generation.
s=u.read_text();s=s.replace("if w==522:assert (n,tot,bad)==(43,1340,[(282,898),(284,900),(286,902),(288,903),(288,904)])","assert (n,tot,len(bad))==COUNTS[w]")
s=s.replace("if w==522:assert rest==[]","assert not rest")
sc={'__file__':str(u),'__name__':'batch','COUNTS':{530:(53,1992,117),588:(119,10566,111)}}
exec(s,sc)
rows=sc['unpack'](sc['OCTROWS']);nt=sc['setenv']()
files=[('W530-E284',284),('W526-E276',276),('W532-E288',288),('W588-E252',252),('W588-E296-T912',296)]
prices=[sc['price'](nt,(D/(name+'.prices')).read_text().strip(),anchor,rows)for name,anchor in files]
sc['olddomain']([530,588],prices)
print('VERIFIED two complete low- and high-side layers',flush=True)
