# A Uniform Perimeter Deficit for the Dirichlet Counting Function on Planar Convex Domains

Peiwei Wu and Qian Peng · **v1.1.0** · December 17, 2026

Corresponding author: Qian Peng (qianpeng@student.unimelb.edu.au)

[Read the paper](main.pdf) · [LaTeX source](main.tex) · [Citation](CITATION.cff)

## Results

Let $\Omega$ be a nonempty bounded open convex set in the plane. For $\lambda>0$,
write $A=|\Omega|$, $R=|\partial\Omega|\sqrt{\lambda}$ and let
$N_D(\Omega,\lambda)$ count Dirichlet eigenvalues **not exceeding** $\lambda$,
with multiplicity. Write $s_+=\max\{s,0\}$.

**Theorem 1.** With an explicit absolute constant $c>0$,

$$
N_D(\Omega,\lambda)\le\left(\frac{A\lambda}{4\pi}-cR\right)_+.
$$

Equation (18) gives an all-scale choice of $c$. If
$\operatorname{diam}(\Omega)\sqrt{\lambda}\ge 10^{20}$, one may take $c=1/20000$.

**Theorem 2.** With an absolute constant $C>0$,

$$
N_D(\Omega,\lambda)\le
\left(\frac{A\lambda}{4\pi}-\frac{R}{16\pi}+C R^{19/20}\right)_+.
$$

The second bound retains one quarter of the Weyl boundary coefficient with
an $O(R^{19/20})$ remainder, uniformly even for degenerating shapes. Neither
bound requires boundary smoothness or a bound on the aspect ratio. The
positive part covers thin domains with zero count.

## Build and verify

Run from the repository root with Tectonic and Python 3:

```sh
tectonic main.tex
python3 verify/audit_constants.py
```

The first command builds `main.pdf`. The second checks numerical inequalities
and the powers of the diameter in Section 9 using exact rational arithmetic.
It does not verify the analytic arguments.
