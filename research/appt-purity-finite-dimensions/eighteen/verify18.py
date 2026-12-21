"""18 x n. See also the local cuts and verification in seventeen."""
from pathlib import Path
import sys
from data18 import BASE, GROUPS, PROBES, MIXTURES, WINNERS, RESERVED, CUTS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"seventeen"))
from verify17 import Case, run


if __name__ == "__main__":
    terms=[tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(18,22,106,WINNERS,BASE,(),None,terms),GROUPS,RESERVED,CUTS)
