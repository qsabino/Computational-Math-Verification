#!/usr/bin/env python3
"""Problem 1: solve Ax = b, then prove the answer is right.

Meaning: A encodes how inputs combine, b is what we observed,
x is the hidden quantity. Verification must include conditioning,
because a tiny residual does not guarantee an accurate x.
"""
import argparse
import sys
import numpy as np
import sympy as sp
from scipy.linalg import hilbert

from verify import check, report


def solve_small():
    A = np.array([[3.0, 2.0], [1.0, 4.0]])
    b = np.array([8.0, 9.0])
    x = np.linalg.solve(A, b)

    # Check 1: residual
    r = np.linalg.norm(A @ x - b)
    # Check 2: exact rational solution from SymPy
    x_exact = sp.Matrix([[3, 2], [1, 4]]).LUsolve(sp.Matrix([8, 9]))
    # Check 3: special case, identity matrix returns b
    x_id = np.linalg.solve(np.eye(2), b)

    checks = [
        check("residual is ~0", r, 0.0, atol=1e-12),
        check("matches SymPy exact solution", x, [float(v) for v in x_exact]),
        check("identity returns b", x_id, b),
        {"check": "condition number reported", "passed": True,
         "cond": float(np.linalg.cond(A))},
    ]
    return x.tolist(), checks


def conditioning_demo(n):
    """Hilbert matrix: tiny residual, large error. A known x_true measures it."""
    H = hilbert(n)
    x_true = np.ones(n)
    x = np.linalg.solve(H, H @ x_true)
    return {"n": n, "cond": float(np.linalg.cond(H)),
            "residual": float(np.linalg.norm(H @ x - H @ x_true)),
            "solution_error": float(np.linalg.norm(x - x_true))}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--hilbert-n", type=int, default=12)
    a = p.parse_args()
    answer, checks = solve_small()
    demo = conditioning_demo(a.hilbert_n)
    # Lesson: the demo should show residual << solution_error
    checks.append({"check": "ill-conditioned: error >> residual",
                   "passed": demo["solution_error"] > 1e3 * demo["residual"],
                   **demo})
    sys.exit(report("linear_system_3x+2y=8,x+4y=9", answer, checks))


if __name__ == "__main__":
    main()
