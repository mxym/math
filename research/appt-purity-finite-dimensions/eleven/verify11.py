"""Exact computation for 11 x n. Reuses the 10 x n proof engine."""
from pathlib import Path
import sys
from certificates11 import BASE, REMOVE, CUT, EXTRA

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from check import Case, verify


ELEVEN = Case(11,35,57,{
    440:(171,119409956), 451:(178,124041523), 462:(185,128336293),
    473:(192,132363946), 484:(199,136178472), 495:(205,139692426),
    506:(212,143219398)
},BASE,REMOVE,CUT,EXTRA)

if __name__ == "__main__":
    verify(ELEVEN)
