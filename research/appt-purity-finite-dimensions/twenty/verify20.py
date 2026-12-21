"""20 x n. A first global cut followed by local vertex cuts."""
from pathlib import Path
import sys
from data20 import BASE, GROUPS, PROBES, MIXTURES, WINNERS, RESERVED, CUTS, NEXT

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"nineteen"))
from verify19 import Case, run


if __name__ == "__main__":
    terms=[tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(20,20,128,WINNERS,BASE,(),None,terms),GROUPS,RESERVED,CUTS,NEXT)
