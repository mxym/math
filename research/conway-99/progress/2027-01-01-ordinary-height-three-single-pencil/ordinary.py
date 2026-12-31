# Canonical ordinary C8 bipartite support; see the linked published classification.
rows=(43,86,89,101,149,172,178,202)
A=[sum(((rows[q]>>x)&1)<<(8+q) for q in range(8)) for x in range(8)]+list(rows)
