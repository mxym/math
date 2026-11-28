# Exact finite replays

Each script uses only the Python 3 standard library:

~~~text
$ python3 check_translated_cylinders.py
cyclic cylinders / two-sided inclusions / disjoint translates: 768 4528 8248

$ python3 check_golden_product.py
strict shift phases / direct even-depth peaks / direct even-depth troughs: 5 10 10
~~~

The first checker computes two-sided words of finite rational proxies directly. It checks the sets of phases in their translated cylinders and the two inclusions with expanded and contracted windows, as well as disjointness of a small family of translates. The second directly sorts both angular cut lists at the even depths immediately before and after the alternating resets, and checks the two exact-rational approximations to the predicted peak and trough factors. Rational proxies have large enough periods for distinct cuts at the tested depths, and they are not claimed to be aperiodic themselves. The symbolic limit identities follow from the proof rather than these finite calculations.
