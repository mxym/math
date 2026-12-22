"""Bind the three fixed rooted graphs to the earlier exact physical catalogue."""
import json, runpy, sys
import verify
charts = runpy.run_path(sys.argv[1], run_name="conway_previous_catalogue")
assert len(charts["REMAIN"]) == 3
keyset = set()
for z, ids in charts["REMAIN"]:
    key = ''.join(map(str, ids))
    keyset.add(key)
    profile = charts["profiles"][z]
    actual = [list(charts["L"][t][i][:3]) for t, i in zip(profile, ids)]
    assert json.loads(json.dumps(actual)) == verify.GR[key]
    print("MATCH", z, ids)
assert keyset == set(verify.GR)
