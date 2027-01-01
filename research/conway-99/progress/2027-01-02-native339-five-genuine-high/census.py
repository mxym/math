"""Exact exceptional-five original-stock census. Reuse the frozen predecessor unchanged, adding one verified global cut."""
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
if len(sys.argv)>1 and sys.argv[1].endswith('verify.py'):p=Path(sys.argv.pop(1)).resolve()
else:p=(here.parent/'2027-01-02-native339-five-exceptional-pair'/'verify.py').resolve()
src=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='1e8f3054c244c1d93fc694315d183b380c2d881aad1c5c551305e6bc0eb5a198'
sig='        if Ereq and Q>=2:'
assert src.count(sig)==1
src=src.replace(sig,'''        if Ereq and Q==2 and Ereq>3*comb(gen,2):continue
        if Ereq and Q==3 and (not gen or Ereq>max(5+3*comb(gen,2),3*comb(gen+1,2),6*comb(gen,2))):continue
''' + sig)
s0='start=[707,705,702,700,697,696,694,691,688]';assert src.count(s0)==1
src=src.replace(s0,'start=[708,707,703,701,698,696,695,692,690]')
exec(compile(src,str(p),'exec'),{'__file__':str(p)})

