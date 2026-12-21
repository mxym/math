#!/usr/bin/env python3
"""Restore the two large compressed station charts and verify their contents."""
import hashlib
from pathlib import Path
here=Path(__file__).absolute().parent
for r,count,sha in [(40,5,"2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4"),(42,4,"0ab88cc8a6b3a1eb87bc28dd3372c4562b53076386d3971f85f399f6c734aa6b")]:
    value=b"".join((here/f"rank{r}.part{i:02d}").read_bytes() for i in range(count))
    assert hashlib.sha256(value).hexdigest()==sha
    (here/f"rank{r}.json.gz").write_bytes(value)
    print("matched rank",r)
