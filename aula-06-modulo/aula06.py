"""Aula 6 - Módulo de um número real e inequações modulares."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = sp.symbols("x", real=True)


def modulo(v):
    """Definição: |v| = v se v >= 0 e |v| = -v se v < 0."""
    return v if v >= 0 else -v


print("--- Módulo e distância ---")
print("|5| =", modulo(5), "  |-1/2| =", modulo(sp.Rational(-1, 2)), "  |0| =", modulo(0))
print("Distância entre -3 e 4 = |-3 - 4| =", modulo(-3 - 4))

print("\n--- Desigualdade triangular: |a + b| <= |a| + |b| ---")
for a, b in [(3, 5), (-3, 5), (-3, -5)]:
    print(f"a = {a:2d}, b = {b:2d}: |a + b| = {abs(a + b)} e |a| + |b| = {abs(a) + abs(b)}")


def centro_e_raio(a, b):
    """O intervalo (a, b) é o conjunto dos x com |x - c| < r."""
    return sp.Rational(a + b) / 2, sp.Rational(b - a) / 2


print("\n--- Centro e raio ---")
for a, b in [(-3, 2), (-6, 4)]:
    c, r = centro_e_raio(a, b)
    print(f"({a}, {b}): centro {c}, raio {r}, diâmetro {2 * r}")

print("\n--- Equações e inequações modulares ---")
print("|x - 2| = |x + 1|  -> x =", sp.solve(sp.Eq(abs(x - 2), abs(x + 1)), x))
print("|x + 3| = 3        -> x =", sp.solve(sp.Eq(abs(x + 3), 3), x))
print("|x - 3| = -1       -> x =", sp.solve(sp.Eq(abs(x - 3), -1), x), "(módulo nunca é negativo)")
for ineq in (abs(x + 1) < 5, abs(x - 1) > 6, abs(x + 6) < 3, abs(x + 1) < abs(x - 1)):
    print(f"{ineq}  ->  S =", sp.solveset(ineq, x, sp.S.Reals))

t = np.linspace(-9, 7, 400)
fig, ax = plt.subplots(figsize=(7, 4))
y = np.abs(t + 1)
ax.plot(t, y, label="y = |x + 1|")
ax.axhline(5, color="tab:red", ls="--", label="y = 5")
ax.fill_between(t, y, 5, where=y < 5, alpha=0.2)
ax.plot([-6, 4], [0, 0], color="tab:green", lw=4, label="solução: (-6, 4)")
ax.plot([-6, 4], [0, 0], "o", mec="tab:green", mfc="white", ms=8)
ax.set(xlabel="x", title="|x + 1| < 5: pontos a menos de 5 unidades de -1")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig(Path(__file__).with_name("aula06.png"), dpi=120, bbox_inches="tight")
plt.show()
