# Exact finite replay

Run `python3 check_schedule.py` and `python3 check_words.py` with the standard library. Exact stdout:

    period sweeps=1200; cancellation schedules=381; full-volume panels=185
    cancellation fixtures=2; sharp component counts=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

    stationary panels=32; word decisions=2040; exact lifts=1962; counts=[2, 4, 8, 14, 24, 36, 54, 76]
    supercritical fixtures=12; separated residue lifts=192; exact orbit probes=576

The first script checks the exact angular/CRT procedure against a separate direct sweep of the whole period, including shrinking multipliers and cancellation. It tests the claimed volume when applicable and explicitly reaches the linear component bound. The second independently tests stationary real-word feasibility by eliminating one variable of a rational linear system, checks binary balance and the classical enumeration, then verifies the lifted word through actual fractional parts. It also constructs the two supercritical return blocks and checks exact rational orbits for small fixed slack. This is finite reproducibility, not an infinite-orbit test.
