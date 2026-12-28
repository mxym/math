"""Restore the pinned integer ledger; no dependency or network."""
from pathlib import Path
import base64,gzip,hashlib
p=Path(__file__).resolve().parent
b=gzip.decompress(base64.b64decode((p/"prices.json.gz.b64").read_bytes()))
assert hashlib.sha256(b).hexdigest()=="c039677d2d9e99c7baa8188994331b5709be349ff01ec6c37029d038ee1d3f09"
(p/"prices.json").write_bytes(b)
print("PASS restored",len(b),"bytes")
