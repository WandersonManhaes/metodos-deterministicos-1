"""Aula 9 - Equações, inequações e sistemas do primeiro e do segundo grau."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x, y = sp.symbols("x y", real=True)

print("--- Equações do primeiro grau ---")
equacoes = [
    ("3x + 5 = 7", sp.Eq(3 * x + 5, 7)),
    ("2x/3 + 3/2 = x/2 + 5/3", sp.Eq(2 * x / 3 + sp.Rational(3, 2), x / 2 + sp.Rational(5, 3))),
    ("2/(3 - x) + 3/2 = 0", sp.Eq(2 / (3 - x) + sp.Rational(3, 2), 0)),
]
for texto, eq in equacoes:
    raiz = sp.solve(eq, x)[0]
    # Conferir é parte da solução: substituímos a raiz na equação original.
    print(f"{texto:24s} -> x = {raiz}   (confere? {bool(eq.subs(x, raiz))})")

print("\n--- Sistemas do primeiro grau ---")
print("3x + 2y = 135 e 4x - y = 15 ->", sp.solve([3 * x + 2 * y - 135, 4 * x - y - 15], [x, y]))
print("3x - 2y = 1 e -x + y = -2   ->", sp.solve([3 * x - 2 * y - 1, -x + y + 2], [x, y]))


def bhaskara(a, b, c):
    """Raízes reais de a.x^2 + b.x + c = 0, com a diferente de zero."""
    if a == 0:
        raise ValueError("Com a = 0 a equação não é do segundo grau.")
    delta = b**2 - 4 * a * c
    if delta < 0:
        return delta, []
    raizes = {(-b + sp.sqrt(delta)) / (2 * a), (-b - sp.sqrt(delta)) / (2 * a)}
    return delta, sorted(raizes)


print("\n--- Equações do segundo grau ---")
for a, b, c in [(1, 3, -10), (1, -3, 0), (3, 0, -48), (1, -4, 4), (1, 0, 9)]:
    delta, raizes = bhaskara(a, b, c)
    print(f"a = {a}, b = {b:2d}, c = {c:3d}: delta = {delta:3d}, raízes reais = {raizes}")

print("\n--- Inequações ---")
for ineq in (-x**2 + x > -6, x**2 - 3 * x > 10, 1 / (x - 1) - 1 / (x + 1) > 0):
    print(f"{ineq}  ->  S =", sp.solveset(ineq, x, sp.S.Reals))

print("\n--- Sistema do segundo grau: parábola e reta ---")
solucoes = sp.solve([x**2 + y - 3, 3 * x - y - 1], [x, y])
print("x^2 + y = 3 e 3x - y = 1 ->", solucoes)

t = np.linspace(-5, 3, 300)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(t, 3 - t**2, label=r"$x^2 + y = 3$")
ax.plot(t, 3 * t - 1, label=r"$3x - y = 1$")
for px, py in solucoes:
    ax.plot(px, py, "o", color="tab:red")
    ax.annotate(f"({px}, {py})", (float(px), float(py)), xytext=(10, -4), textcoords="offset points")
ax.set(xlabel="x", ylabel="y", title="A solução do sistema são os pontos de encontro")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig(Path(__file__).with_name("aula09.png"), dpi=120, bbox_inches="tight")
plt.show()
