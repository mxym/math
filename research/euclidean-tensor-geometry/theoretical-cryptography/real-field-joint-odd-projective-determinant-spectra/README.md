# Joint odd determinant spectra over real number fields

This proves the exact additive dimension spectrum for prescribed odd-primary magnitude groups of finite rational-over-K projective representations, for any real number field K at a chosen embedding. The cyclotomic factor is one joint relative degree. Replacing it by a product of individual relative degrees is generally wrong.

The explicit field Q(sqrt(21)) leaves both single-prime spectra unchanged but halves the joint minimum for types C3^2 and C7^2, from 252 to 126. An explicit odd-symbol model realizes 126. Totally real diagonal cyclotomic subfields yield arbitrarily large joint savings with all individual spectra unchanged.

    sha256sum -c SHA256SUMS
    python3 -B verify_exact_joint_symbols.py
    python3 -B verify_cyclotomic_indices.py

PROOF.md is the complete proof. RESULTS.txt records two standard-library exact replays. The theorem does not prescribe individual radical supports, does not cover nonreal base embeddings or a jointly specified dyadic component, and says nothing about deployed systems.
