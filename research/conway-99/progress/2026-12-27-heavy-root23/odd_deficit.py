"""Checking the integral endpoint arithmetic from ODD_DEFICIT.md."""
assert all(c <= c*(c-1) for c in range(0,15,2))
assert [s for s in range(1,10,2) if 14*s<=2*s*(s-1)]==[9]
assert 23*99-16*142==5
assert (23*99-9)//16==141
print("PASS: nonempty odd even-neighbor supports have weight at least 9; D=142 has deficit 5; D<=141.")
