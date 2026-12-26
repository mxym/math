"""Reassemble the split frozen certificate files exactly."""
from pathlib import Path
import hashlib,json
root=Path(__file__).parent
for name,desc in json.loads((root/'parts.json').read_text()).items():
    data=b''.join((root/p).read_bytes() for p in desc['parts'])
    assert len(data)==desc['bytes'] and hashlib.sha256(data).hexdigest()==desc['sha256'],name
    (root/name).write_bytes(data)
    print('PASS',name,len(data),desc['sha256'])
