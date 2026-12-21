"""15 x n. The tail is handled by the exact-onset theorem."""
from pathlib import Path
import sys
from data15 import BASE, GROUPS, PROBES, MIXTURES, WINNERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fourteen"))
from verify14 import Case, run


if __name__ == "__main__":
    terms = [tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(15,26,78,WINNERS,BASE,(),None,terms),GROUPS)
