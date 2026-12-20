"""Emit only the first 10000 source six-tuples for an independent edge-subset test; not a whole-case proof."""
from pathlib import Path
s=Path('exactsrc.cpp').read_text()
src='if(!left){for(auto &r:ex)if(r.remain)return;process();return;}'
dst='if(!left){for(auto &r:ex)if(r.remain)return;for(int i=0;i<KS0;i++)printf("%d%c",id[i],i==KS0-1?10:32);process();return;}'
assert s.count(src)==1
Path('control.cpp').write_text(s.replace(src,dst))
