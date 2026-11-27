# Computational Math Verification Practice

Solved math problems using NumPy, SciPy, and SymPy. **Every answer is checked using a second method** to make sure it is correct before being reported.

## The rule
Solve the problem, then check that the answer is correct in four ways:

- **Residual:** Check how closely the answer satisfies the original equations.
- **Independent method:** Solve it using a different approach and compare the results.
- **Special case:** Test the solution with a simple example where the answer is already known.
- **Convergence:** Check that the method reaches the correct answer as it runs.

Each script prints the results in JSON format and returns an error code if any check fails.

## Run
```
pip install -r requirements.txt
python p01_linear_systems.py
```

## Problems (status)
- [x] 01 Linear systems and conditioning
- [ ] 02 Root finding (brentq vs SymPy nroots)
- [ ] 03 Least squares (residual orthogonality, normal equations)
- [ ] 04 ODE initial-value problem (analytic solution, convergence order)
- [ ] 05 Numerical integration (quad vs closed form)
- [ ] 06 Small linear program (linprog vs vertex enumeration and duality)
