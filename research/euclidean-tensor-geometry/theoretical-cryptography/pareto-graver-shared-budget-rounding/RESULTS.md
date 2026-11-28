# Supplementary exact checks

    bounded Pareto mixture panels / optimal support pairs / one-sided lower tests: 242 119 18
    global rounding panels / exact dependency eliminations / positive excess / fractional labels: 225 776 200 375

The first checker constructs small bounded integer fibres, finds minimal representatives, and independently enumerates feasible basic support weights for the dominated quadratic-average problem. It checks all distinct optimal basic supports it encounters and the lower witness from mixed primitive directions. The second uses exact proportional-column elimination instead of a linear solver to remove global fractional choices, then checks a dimension-sensitive cap allowance with rational weights. Finite checks are not the algorithmic proof.
