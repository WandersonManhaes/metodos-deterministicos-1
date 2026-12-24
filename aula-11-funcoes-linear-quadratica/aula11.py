"""Aula 11 - Gráficos: as funções linear afim e quadrática."""
from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def reta_por_dois_pontos(P, Q):
    """Coeficientes de y = a.x + b. O coeficiente a é (variação de y)/(variação de x)."""
    if P[0] == Q[0]:
        raise ValueError("Reta vertical: não é gráfico de função.")
    a = Fraction(Q[1] - P[1], Q[0] - P[0])
    return a, P[1] - a * P[0]


print("--- Função linear afim ---")
a, b = reta_por_dois_pontos((-1, 2), (0, 5))
print(f"Por (-1, 2) e (0, 5): y = {a}x + {b}")
# Dado: quando x aumenta 1, y diminui 2; e y(3) = -1.
a = -2
b = -1 - a * 3
print(f"Com a = -2 passando por (3, -1): y = {a}x + {b}")
print("Raiz de y = x + 2 (corta o eixo x): x =", Fraction(-2, 1))


def analisar_parabola(a, b, c):
    """Raízes, vértice, concavidade e ponto no eixo y de y = a.x^2 + b.x + c."""
    delta = b * b - 4 * a * c
    raizes = []
    if delta >= 0:
        raizes = sorted({(-b - delta**0.5) / (2 * a) + 0.0, (-b + delta**0.5) / (2 * a) + 0.0})
    vertice = (Fraction(-b, 2 * a), Fraction(-delta, 4 * a))
    return delta, raizes, vertice


print("\n--- Função quadrática ---")
parabolas = [(1, -1, -2), (-1, 2, 0), (1, 2, 2)]
for a, b, c in parabolas:
    delta, raizes, (xv, yv) = analisar_parabola(a, b, c)
    print(f"a = {a}, b = {b}, c = {c}")
    print(f"  concavidade para {'cima' if a > 0 else 'baixo'}; delta = {delta}; raízes reais: {raizes}")
    print(f"  vértice ({xv}, {yv}); corta o eixo y em (0, {c})")

fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for ax, (a, b, c) in zip(axes, parabolas):
    _, raizes, (xv, yv) = analisar_parabola(a, b, c)
    t = np.linspace(float(xv) - 3, float(xv) + 3, 200)
    ax.plot(t, a * t**2 + b * t + c)
    ax.plot(float(xv), float(yv), "o", color="tab:red", label="vértice")
    if raizes:
        ax.plot(raizes, [0] * len(raizes), "s", color="tab:green", label="raízes")
    ax.axvline(float(xv), color="gray", ls=":", label="eixo de simetria")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_title(f"a = {a}, b = {b}, c = {c}")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
fig.savefig(Path(__file__).with_name("aula11.png"), dpi=120, bbox_inches="tight")
plt.show()
