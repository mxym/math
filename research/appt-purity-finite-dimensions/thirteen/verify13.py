"""13 x n, using the grouped cuts introduced in the 12 x n proof."""
from pathlib import Path
import sys
from data13 import BASE, GROUPS, PROBES, MIXTURES, WINNERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"twelve"))
from verify12 import Case, run

if __name__ == "__main__":
    terms = [tuple((w,PROBES[j]) for w,j in o) for o in MIXTURES]
    run(Case(13,30,102,WINNERS,BASE,(),None,terms),GROUPS)
