# Reproducible finite checks

Run with standard-library Python:

    python3 -B check_diamond_geometry.py
    python3 -B check_information_repair.py

Expected stdout, respectively:

    triples / diamond failures / zero bases; charts / blocks / verified spans: 120 12 49 42 194 357
    diamond tables / scale fixtures; repairs / exact squares / preserved / enlarged: 58 15 22 13312 11 8

The first check uses exact rational ranks to test the local geometric certificate and independently compares the recovered rational coordinate signatures with known chart signatures. The second uses rigorous rational logarithm enclosures, confirms the two scales in finite probability tables, and checks both types of support behavior and all square conditional independences of the corresponding factored laws. These finite checks do not replace the proofs.
