# A Uniform Perimeter Deficit for the Dirichlet Counting Function on Planar Convex Domains

**Authors:** Peiwei Wu, Qian Peng (`qianpeng@student.unimelb.edu.au`)

## Summary

We establish a shape-uniform, scale-uniform quantitative perimeter deficit for the Dirichlet eigenvalue counting function $N_D(\Omega,\lambda) = \#\{j : \lambda_j(-\Delta^D_\Omega) \le \lambda\}$ on every nonempty bounded open convex set $\Omega \subset \mathbb{R}^2$, with no smoothness, curvature, or aspect-ratio assumptions:

1. **All-scale uniform perimeter deficit (Theorem 1):** There exists an explicit universal constant $c > 0$ such that for every bounded planar convex domain $\Omega$ and every $\lambda > 0$,
   $$N_D(\Omega,\lambda) \le \left(\frac{|\Omega|\lambda}{4\pi} - c\,|\partial\Omega|\sqrt{\lambda}\right)_+,$$
   and hence $|\Omega|\lambda_k(\Omega) \ge 4\pi k + 4\pi c\,|\partial\Omega|\sqrt{\lambda_k(\Omega)}$ for every $k \ge 1$ (with $c = 1/20000$ whenever $\operatorname{diam}(\Omega)\sqrt{\lambda} \ge 10^{20}$).
2. **Quarter-Weyl boundary coefficient with shape-independent power saving (Theorem 2):** Writing $R = |\partial\Omega|\sqrt{\lambda}$,
   $$N_D(\Omega,\lambda) \le \left(\frac{|\Omega|\lambda}{4\pi} - \frac{1}{16\pi}|\partial\Omega|\sqrt{\lambda} + O\!\left(R^{23/24}\right)\right)_+,$$
   with an absolute, domain-independent implied constant.

The proof is purely analytic and self-contained, combining a self-contained unitary boundary transport and Herglotz spectral-input formulation for smooth strictly convex domains, finite-dimensional eigenangle tracking, oscillatory-integral Schur/Plancherel frame bounds along local tangent approximations, rectangular slicing in the thin regime, short-path Taylor estimates on the bounded range, and smooth convex outer approximation.

## Files

- `main.tex` — LaTeX source of the 23-page manuscript
- `main.pdf` — Compiled manuscript PDF
- `verify/audit_constants.py` — Standalone exact rational arithmetic check of the numerical inequalities and exponents

## Reproduction

```bash
python3 -B verify/audit_constants.py
tectonic -X compile main.tex
```
