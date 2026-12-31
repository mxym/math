# The 22-line star loses s=34; two eleven-tip boundary prices

Zhang, Yongxian

For ordinary 016 stars on every palette, with notation k,j,m,s,P from the [full-degree split](../2027-01-01-ordinary-star-full-degree-split/README.md), we prove

|k|j|m|s|Conclusion|
|--:|--:|--:|--:|:--|
|12|5|22|34|impossible|
|11|4|19|32|P≥96|
|11|5|18|32|P≥85|

The first row and the previous split give s≥35 in that 22-line star. The second and third are the only remaining s for those two (k,j,m) signatures; the local inequalities do not themselves exclude either signature.

Apply the [four-tip block price](../2027-01-01-ordinary-diamond-star-excludes-35/README.md). The included coarse rows are checked for every possible number of high tips (full degree at least seven). All affordable coarse branches are checked on every mate orbit of the actual high subset; this gives the second and third rows without further subdivision.

For the first row exactly one mate orbit still needs a test: five high tips, containing both unpaired tips and containing no complete mate pair. Label the two high unpaired tips and fix their exact full degrees. They can be permuted while fixing the remaining active mate pairs, so it suffices to take 7≤c₁≤c₂≤11, all 15 possibilities. Add the stated degree and its mate's stated degree (or zero for unspecified) as two more tags, and retain a tip column only if its degree agrees. Count distinct permissible neighbors of each refined tag, subtracting the tip itself and its mate exactly as before, now including both refined tags. The same full-edge, private-role and three-tip multiplicities are then matched on these new tags. This introduces no assumption about edges incident to the named tips. All fifteen choices force P≥940>binomial(22,2)=231.

Run python3 -IB verify.py. Standard library only. The verifier regenerates all coarse branches and every required refined frame, verifies every rounded-column error after multiplying by an upper bound for actual population mass, and checks complete coverage of the last fifteen ordered-degree representatives. Numeric prices are signed exact integers; no optimizer or network is needed.
