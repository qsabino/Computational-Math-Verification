"""Shared verification helpers: every problem reports PASS/FAIL checks."""
import json
import numpy as np


def check(name, got, expected, rtol=1e-9, atol=1e-12):
    """Compare got to expected with a stated tolerance; return a result dict."""
    got, expected = np.asarray(got, float), np.asarray(expected, float)
    ok = bool(np.allclose(got, expected, rtol=rtol, atol=atol))
    err = float(np.max(np.abs(got - expected)))
    return {"check": name, "passed": ok, "max_abs_error": err,
            "rtol": rtol, "atol": atol}


def report(problem, answer, checks):
    """Print one JSON line and return a process exit code (0 = all passed)."""
    out = {"problem": problem, "answer": answer, "checks": checks,
           "all_passed": all(c["passed"] for c in checks)}
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if out["all_passed"] else 1
