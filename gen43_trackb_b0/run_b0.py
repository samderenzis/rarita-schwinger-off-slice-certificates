"""B0 run: M0 on the frozen bundle -> generate B0 certificates and controls -> ONE frozen verify_batch over the
existing B6.6.1 certificates + B0 positives + controls -> regression comparison -> T-O1LINK -> report.

This module only orchestrates.  The proof-bearing code is gen43_trackb_b0/checker.py (registered in memory into the
unchanged frozen verifier) and the frozen verifier itself.  No existing file is written or modified.
A run is evidence only when the owner runs it under a written execution authorization (stage S10).
"""
import datetime
import json
import os
import platform
import shutil
import tempfile

from gen43_trackb import canon
from gen43_trackb.mv import verifier as V
from gen43_trackb.stageb import bundle_m0 as BM

from . import B0_CHECKER_VERSION, B0_PACKAGE_VERSION
from . import generate_b0 as GEN
from . import negative_b0 as NEG
from . import register as RG

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXISTING = os.path.join(ROOT, "gen43_trackb", "stageb", "certificates")
REFERENCE_REPORT = os.path.join(ROOT, "reference_outputs", "deterministic", "stage_b_report.json")
O1_PARENT = "G5-B42-explicit-chain-tau=11/100"
O1_ID = "G5-B42-NEG-O1-tau=11/100"
PREREG_PB_EXPECTED = 328


def _safe(name):
    return "".join(ch if ch.isalnum() or ch in "-_.=" else "_" for ch in name)


def load_existing():
    certs = []
    for fn in sorted(os.listdir(EXISTING)):
        if fn.endswith(".json"):
            with open(os.path.join(EXISTING, fn), "rb") as f:
                certs.append(json.loads(f.read().decode("utf-8")))
    return certs


def t_o1link(batch, certs):
    """T-O1LINK (package v5 7.4, assertions A1-G3).  Returns (all_pass, {assertion: bool})."""
    from fractions import Fraction
    from . import checker as CK
    from . import qitheta as QT
    from gen43_trackb.mv import poly as UP
    a = {}
    rs = [r for r in batch["results"] if r["claim_id"] == O1_PARENT]
    ro = [r for r in batch["results"] if r["claim_id"] == O1_ID]
    a["A1 parent present once"] = len(rs) == 1
    a["A2 O1 present once"] = len(ro) == 1
    a["A3 same batch"] = a["A1 parent present once"] and a["A2 O1 present once"]
    if not a["A3 same batch"]:
        return False, a
    rp, r1 = rs[0], ro[0]
    cp = next(c for c in certs if c["claim_id"] == O1_PARENT)
    c1 = next(c for c in certs if c["claim_id"] == O1_ID)
    a["B1 parent CERTIFIED"] = rp["verdict"] == "CERTIFIED"
    a["B2 parent input-bound"] = rp["input_hashes_status"] == "VERIFIED against M0 record"
    a["B3 parent claim type"] = cp["claim_type"] == "g5_explicit_chain"
    top = ("schema_version", "system", "claim_type", "coefficient_representation", "variables", "depends_on",
           "input_hashes")
    objs = ("model", "point", "theta", "covector", "scope", "dependency_hashes", "r", "v", "nonzero_v_index")
    a["C1 copied fields equal"] = all(canon.to_bytes({"x": cp.get(k)}) == canon.to_bytes({"x": c1.get(k)}) for k in top) \
        and all(canon.to_bytes({"x": cp["objects"].get(k)}) == canon.to_bytes({"x": c1["objects"].get(k)}) for k in objs)
    par = c1["objects"].get("o1_parent", {})
    a["C2 parent claim_id recorded"] = par.get("claim_id") == O1_PARENT
    a["C3 parent hash recorded"] = par.get("certificate_sha256") == rp["certificate_sha256"] == \
        canon.sha256_bytes(canon.to_bytes(cp))
    o, op = c1["objects"], cp["objects"]
    p = QT.qpoly_from_json(op["theta"]["p"])
    xi = [QT.q_from_str(x) for x in op["covector"]["xi"]]
    xi1 = [QT.q_from_str(x) for x in o["covector"]["xi"]]
    w_ = QT.q_from_str(op["point"]["w"])
    pip = QT.q_from_str(op["point"]["pip"])
    Bc, Lm, C1m, d0 = CK.point_objects(op["model"], xi, w_, pip)
    Bc1, Lm1, _, d01 = CK.point_objects(o["model"], xi1, QT.q_from_str(o["point"]["w"]), QT.q_from_str(o["point"]["pip"]))
    a["C4 same P and L rebuilt"] = Bc == Bc1 and Lm == Lm1 and d0 == d01
    a["D1 v identical"] = o["v"] == op["v"]
    n = QT.vec_from_json(o["o1_perturbation"]["n"], 16)
    w0 = QT.vec_from_json(op["w"], 16)
    w1 = QT.vec_from_json(o["w"], 16)
    a["E1 w_O1 = w_pos + n"] = all(QT.zero_mod(QT.zsub(QT.zsub(x1, x0), nn), p) for x1, x0, nn in zip(w1, w0, n))
    a["E2 n nonzero"] = not all(QT.zis_zero(x) for x in n)
    a["F1 L n = 0"] = all(QT.zis_zero(x) for x in QT.mat_vec(Lm, n, p))
    M, _ = CK.m_const()
    Mz = CK.const_mat_elems(M)
    r = QT.q_from_str(op["r"])
    rd0 = QT.zscale_q(d0, (r, Fraction(0)))
    mform = QT.vec_sub(QT.mat_vec(Bc, n, p), QT.vec_scale(QT.mat_vec(Mz, n, p), rd0, p))
    a["F2 (P - r) n != 0 (M-form)"] = not all(QT.zero_mod(x, p) for x in mform)
    st = r1.get("details", {}).get("b0_stages", [])
    before = ["[SCHEMA]", "[ISOLATION]", "[FACTOR-DIV]", "[FACTOR-ROOT]", "[FACTOR-IRRED]", "[BINDING]",
              "[CONVENTION]", "[R]", "[M-CONST]", "[CHAIN-b]"]
    a["G1 stage trace"] = st[:len(before)] == [[t, "PASS"] for t in before] and st[len(before):] == [["[CHAIN-c]", "FAIL"]]
    a["G2 O1 REFUTED"] = r1["verdict"] == "REFUTED"
    a["G3 reason starts [CHAIN-c]"] = r1["reason"].startswith("[CHAIN-c]")
    return all(a.values()), a


def run(zip_path, owner_digest, out, log=print):
    if os.path.exists(out):
        shutil.rmtree(out)
    det = os.path.join(out, "deterministic")
    os.makedirs(det)
    tmp = tempfile.mkdtemp(prefix="gen43_b0_")
    try:
        rec, inputs = BM.stage(zip_path, owner_digest, os.path.join(tmp, "bundle"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    canon.write(os.path.join(det, "m0_record.json"), rec)
    log(f"M0: {rec['status']}  ({rec['reason']})")
    if rec["status"] != "PASS":
        log("B0 stops: M0 failed closed; nothing was generated or verified.")
        return 2
    ir = BM.input_record(inputs)
    canon.write(os.path.join(det, "verified_inputs.json"), ir)

    existing = load_existing()
    log(f"existing B6.6.1 certificates: {len(existing)}")
    positives = GEN.certificates(EXISTING)
    controls, notes = NEG.controls(positives, EXISTING)
    log(f"B0 positive certificates generated: {len(positives)}; controls: {len(controls)}; notes: {notes or 'none'}")
    for name, group in (("certificates_b0", positives), ("controls_b0", controls)):
        d = os.path.join(det, name)
        os.makedirs(d)
        for c in group:
            canon.write(os.path.join(d, _safe(c["claim_id"]) + ".json"), c)

    registered = RG.register()
    allc = existing + positives + controls
    RG.set_batch(allc)
    try:
        batch = V.verify_batch(allc, ir, inputs)
    finally:
        RG.clear_batch()
    vdir = os.path.join(det, "verifier")
    os.makedirs(vdir)
    for r in batch["results"]:
        canon.write(os.path.join(vdir, _safe(r["claim_id"]) + ".json"), r)
    res = {r["claim_id"]: r for r in batch["results"]}

    # regression: existing verdicts against the B6.6.1 reference report
    with open(REFERENCE_REPORT, "rb") as f:
        ref = json.loads(f.read().decode("utf-8"))
    ref_v = ref["verdicts"]
    reg_ok = len(existing) == PREREG_PB_EXPECTED and all(res[c["claim_id"]]["verdict"] == ref_v.get(c["claim_id"])
                                                          for c in existing)
    reg_hash_ok = all(res[c["claim_id"]]["certificate_sha256"] == ref["certificate_sha256"].get(c["claim_id"])
                      for c in existing)
    pos_ok = all(res[c["claim_id"]]["verdict"] == "CERTIFIED" for c in positives)
    ctl_rows, ctl_ok_pre, ctl_ok_sup = [], True, True
    for c in controls:
        o, r = c["objects"], res[c["claim_id"]]
        ok = r["verdict"] == o["expected_verdict"] and r["reason"].startswith(o["expected_tag"])
        pre = o["control_id"] in NEG.PRE_REGISTERED
        if pre:
            ctl_ok_pre &= ok
        else:
            ctl_ok_sup &= ok
        ctl_rows.append({"control_id": o["control_id"], "claim_id": c["claim_id"], "pre_registered": pre,
                         "expected": [o["expected_verdict"], o["expected_tag"]], "got": [r["verdict"], r["reason"]],
                         "pass": ok})
    missing_pre = [x for x in NEG.PRE_REGISTERED if x not in {c["objects"]["control_id"] for c in controls}]
    link_ok, link = t_o1link(batch, allc)
    report = {
        "stage": "B0", "package_version": B0_PACKAGE_VERSION, "b0_checker_version": B0_CHECKER_VERSION,
        "verifier_version": V.VERIFIER_VERSION, "registered_claim_types": registered,
        "m0_status": rec["status"], "owner_zip_digest": rec["owner_zip_digest"],
        "batch_structure_status": batch["batch_structure_status"], "summary": batch["mathematical_summary"],
        "positives": {c["claim_id"]: res[c["claim_id"]]["verdict"] for c in positives},
        "positives_all_certified": pos_ok,
        "regression_existing_verdicts_match_reference": reg_ok,
        "regression_existing_certificate_hashes_match_reference": reg_hash_ok,
        "controls": ctl_rows, "controls_pre_registered_all_as_expected": ctl_ok_pre,
        "controls_supplementary_all_as_expected": ctl_ok_sup, "pre_registered_controls_not_built": missing_pre,
        "control_notes": notes, "t_o1link": link, "t_o1link_pass": link_ok,
        "scope_note": ("POINTWISE claims at the four registered points only. CERTIFIED means the B0 checker and the "
                       "frozen verifier checked the stated exact identities; it is not human verification."),
    }
    canon.write(os.path.join(det, "b0_report.json"), report)
    lines = []
    for root, _, files in os.walk(det):
        for fn in files:
            pth = os.path.join(root, fn)
            rel = os.path.relpath(pth, det).replace(os.sep, "/")
            lines.append(f"{canon.sha256_file(pth)}  {rel}\n")
    with open(os.path.join(det, "SHA256SUMS"), "wb") as f:
        f.write("".join(sorted(lines, key=lambda s: s[66:])).encode("utf-8"))
    digest = canon.sha256_file(os.path.join(det, "SHA256SUMS"))
    manifest = {"python": platform.python_version(), "platform": f"{platform.system()} {platform.machine()}",
                "time_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                "package_version": B0_PACKAGE_VERSION}
    with open(os.path.join(out, "run_manifest.json"), "wb") as f:
        f.write(canon.to_bytes(manifest))
    log(f"verify_batch: structure {batch['batch_structure_status']}; summary {batch['mathematical_summary']}")
    log(f"B0 positives all CERTIFIED: {pos_ok}")
    log(f"regression (existing 328 verdicts and hashes = B6.6.1 reference): {reg_ok and reg_hash_ok}")
    log(f"pre-registered controls as expected: {ctl_ok_pre}; not built: {missing_pre or 'none'}")
    log(f"supplementary controls as expected: {ctl_ok_sup}")
    log(f"T-O1LINK: {'PASS' if link_ok else 'FAIL'}")
    ok = (batch["batch_structure_status"] == "PASS" and pos_ok and reg_ok and reg_hash_ok and ctl_ok_pre
          and ctl_ok_sup and link_ok and not missing_pre)
    log("B0 CHECKS ALL PASS" if ok else "B0 CHECKS: NOT ALL PASS (see deterministic/b0_report.json)")
    log(f"deterministic SHA256SUMS sha256: {digest}")
    return 0 if ok else 1
