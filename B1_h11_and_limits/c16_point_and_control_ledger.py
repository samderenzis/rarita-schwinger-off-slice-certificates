# GEN43 C16 (bookkeeping; Claude-written 2026-11-29 19:50 CT). Standard library only.
"""C16: mechanical ledger of every test point and control used by C9, C10, C11 (round-5 review, F3).
Reads c10_result.json and c11_result.json (which store eps and tau of every point) and the C9 control rule
(eps + 0.001 at the four certified points, from c9_pencil_hyperbolizer.py --control, which C11 repeats), writes
c16_ledger.csv (one row per use, with a 'distinct_id') and prints the distinct counts.  Two uses are the same point when
eps and tau agree to 1e-6 (the tau = 9/100 and 1/20 seeds sample the same lower branch at eps values that differ by
under 1e-8, because their C5 range ends differ in the ninth digit; on that branch d tau / d eps is small, so their tau agree to 1e-9)."""
import os, json, csv
HERE = os.path.dirname(os.path.abspath(__file__))
c10 = json.load(open(os.path.join(HERE, "c10_result.json")))
c11 = json.load(open(os.path.join(HERE, "c11_result.json")))
rows = []
for x in c10["A_curves"]:
    rows.append(("C10-A curve sample", "test", x["from_point"][:34], x["eps"], x["tau"]))
rows.append(("C10-B paper witness", "test", "witness", 0.0, 0.1))
for x in c10["D_controls"]:
    t = 0.1 + 0.001 if x["tau"] == "1/10 + 1/1000" else float(x["tau"])
    rows.append(("C10-D control", "control", "", float(x["eps"]), t))
for x in c11["points"]:
    kind = "control" if "CONTROL" in x["point"] else "test"
    rows.append(("C11", kind, x["point"][:34], x["eps"], x["tau"]))
for x in c11["points"][:4]:   # C9 --control uses the same rule as C11's four-point controls
    rows.append(("C9 --control", "control", x["point"][:34], x["eps"] + 0.001, x["tau"]))
key = lambda e, t: (round(e, 6), round(t, 6))
ids, out = {}, []
for src, kind, note, e, t in rows:
    k = (kind, key(e, t))
    ids.setdefault(k, len(ids) + 1)
    out.append([src, kind, note, f"{e:.12f}", f"{t:.12f}", ids[k]])
with open(os.path.join(HERE, "c16_ledger.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["source", "kind", "note", "eps", "tau", "distinct_id"]); w.writerows(out)
tests = {k for k in ids if k[0] == "test"}; ctrls = {k for k in ids if k[0] == "control"}
c10curve = {key(x["eps"], x["tau"]) for x in c10["A_curves"]}
print(f"C10 curve samples: {len(c10['A_curves'])} listed, {len(c10curve)} distinct")
print(f"all test points (C10 curves, witness, C11 four points + witness): {len(tests)} distinct")
print(f"all controls (C9, C10, C11): {sum(1 for r in out if r[1] == 'control')} listed, {len(ctrls)} distinct")
print("wrote c16_ledger.csv")
