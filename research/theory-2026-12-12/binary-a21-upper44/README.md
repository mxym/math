# Binary codes at length 21 and distance 10: upper bound 44

The bound is for arbitrary binary codes, not only linear codes. With the known size-42 construction it gives **42 ≤ A₂(21,10) = A₂(20,9) ≤ 44**. The exact maximum is not asserted.

The proof excludes an even 45-word code by splitting on the number of pairs at distance 20. The packages below cover all cases, including those with one or no distance-20 pairs. An independent review checked the argument and fully repeated the finite graph computations and the integer certificate checks.

## Complete replay package

Download [binary-a21-upper44.zip](binary-a21-upper44.zip) (2,842,169 bytes; SHA-256 `c1ce753d48d88ecc70b504bf1599d0defcb68bd4432915f8ed279112fa362061`). Extract into a fresh directory and begin with the enclosed `binary-a21-upper44/README.md`. Run:

```sh
sha256sum binary-a21-upper44.zip
unzip binary-a21-upper44.zip
cd binary-a21-upper44
sha256sum -c SHA256SUMS
for part in Upper45 Three Two One Upper44; do
    (cd "$part" && sha256sum -c SHA256SUMS) || exit 1
done
```

The proof and replay order are Upper45 → Three → Two → One → Upper44. Both the scripts and all the original certificates are included. The verification of dual data uses exact integer arithmetic, not trust in a floating-point solver. See each enclosed README for prerequisites and full replay commands.
