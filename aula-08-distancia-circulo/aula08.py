"""Aula 8 - Distância entre pontos do plano e equação do círculo."""
from math import sqrt
from pathlib import Path

import matplotlib.pyplot as plt
import sympy as sp

x, y = sp.symbols("x y", real=True)


def distancia(P, Q):
    """d(P, Q) = raiz de (x1 - x2)^2 + (y1 - y2)^2 (Teorema de Pitágoras)."""
    return sp.sqrt((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2)


print("--- Distância ---")
for P, Q in [((3, 2), (1, 6)), ((-1, 3), (-7, -7)), ((-2, 3), (-2, 0))]:
    d = distancia(P, Q)
    print(f"d({P}, {Q}) = {d} = {float(d):.4f}")


def equidistantes(A, B):
    """Reta dos pontos (x, y) com d(P, A) = d(P, B)."""
    dif = (x - A[0]) ** 2 + (y - A[1]) ** 2 - (x - B[0]) ** 2 - (y - B[1]) ** 2
    return sp.Eq(sp.expand(dif), 0)


print("\n--- Pontos equidistantes de A e B ---")
for A, B in [((-1, 0), (-1, 3)), ((-1, 0), (0, -1))]:
    eq = equidistantes(A, B)
    print(f"A = {A}, B = {B}: {eq.lhs} = 0  -> y =", sp.solve(eq, y)[0])

# Ponto (0, a) do eixo y equidistante de (-2, 3) e (3, 0)
a = sp.solve(equidistantes((-2, 3), (3, 0)).subs(x, 0), y)[0]
print("No eixo y, equidistante de (-2, 3) e (3, 0): (0,", a, ")")

print("\n--- Círculo ---")
centro, raio = (-2, 1), 2
eq = sp.expand((x - centro[0]) ** 2 + (y - centro[1]) ** 2 - raio**2)
print(f"Centro {centro} e raio {raio}: {eq} = 0")


def centro_e_raio(D, E, F):
    """Completa quadrados em x^2 + y^2 + D.x + E.y + F = 0."""
    a, b = sp.Rational(-D) / 2, sp.Rational(-E) / 2
    r2 = a**2 + b**2 - F
    if r2 <= 0:
        raise ValueError("A equação não representa um círculo.")
    return (a, b), sp.sqrt(r2)


print("x^2 + 2x + y^2 - 3 = 0  -> centro e raio:", centro_e_raio(2, 0, -3))
print("x^2 + y^2 - 4y - 12 = 0 -> centro e raio:", centro_e_raio(0, -4, -12))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
ax1.plot([3, 1], [2, 6], "o-", color="tab:blue")
ax1.plot([3, 1, 1], [2, 2, 6], "--", color="gray")
ax1.text(3.1, 1.7, "P (3, 2)")
ax1.text(0.6, 6.2, "Q (1, 6)")
ax1.text(2.1, 4.2, f"d = {sqrt(20):.2f}", color="tab:blue")
ax1.set(xlim=(0, 5), ylim=(1, 7), title="Distância pelo Teorema de Pitágoras")
ax2.add_patch(plt.Circle(centro, raio, fill=False, color="tab:orange", lw=2))
ax2.plot(*centro, "o", color="tab:orange")
ax2.set(xlim=(-5, 2), ylim=(-2, 4), title="Círculo de centro (-2, 1) e raio 2")
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula08.png"), dpi=120, bbox_inches="tight")
plt.show()
