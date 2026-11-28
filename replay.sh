#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
(
    cd conjecture-1
    sha256sum -c SHA256SUMS
    python3 -B verify_quotient.py
    python3 -B verify_forbidden_ratios.py
)
(
    cd conjecture-2
    sha256sum -c SHA256SUMS
    python3 -B verify_support_law.py
    python3 -B verify_etale_orders.py
)
(
    cd conjecture-3
    sha256sum -c SHA256SUMS
    python3 -B verify_laurent_identity.py
    python3 -B verify_finite_window.py
)
(
    cd conjecture-4
    sha256sum -c SHA256SUMS
    python3 -B verify_fixed_pair.py
    python3 -B verify_density_cells.py
)
printf '%s\n' 'PASS: all four proof bundles replayed'
