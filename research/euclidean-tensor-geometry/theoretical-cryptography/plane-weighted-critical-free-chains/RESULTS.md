# Exact fixture replays

Both standard-library Python 3 scripts exited 0.

```text
$ python3 verify_plane_proximity_plateaux.py
generated proximity configurations and satellite centers: 240 308
free plateau centers and weighted defect checks: 481 41004
$ python3 verify_crt_and_contact.py
CRT projection congruences and exact monomial blowup charts: 17 22
sharp contact and degree identities: 84
```

The first verifies the numerical equality recursion on generated proximity forests including satellite blow-ups, for many positive weight choices. The second checks rational polynomial CRT selectors, local monomial weak-transform charts, and exact high-contact sharp examples. These finite fixtures check calculations, not the general surface geometric arguments.
