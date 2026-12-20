The six optional A2 marginal cuts are unnecessary for the A3 theorem. Replacing the restricted catalogue by all 19 entries on *both* sides of every gluing, the direct run still gives no physical result, and the only simultaneous gluing remains the four-high K4 from base zero. The all-19 results in double14-A3all.log are complete. After generating the double14-A2forms.tsv by the README instructions, run:

```sh
python3 double14_A3all.py > replay19.log
diff -u double14-A3all.log replay19.log
```

This proof path does not use the maximum-three double-site edge bound, word-count certificates, or previous partial hull exclusions. It only needs the signed 14-point template, its four-contact outside bound, and the original virtual Gram determinant for the count of 112.
