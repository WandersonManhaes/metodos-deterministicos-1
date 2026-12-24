"""Aula 18 - Limites laterais e propriedades dos limites."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x, t, a = sp.symbols("x t a", real=True)

print("--- Racionalizar o numerador ---")
expr = (sp.sqrt(2 * t + 1) - 3) / (t**2 - 3 * t - 4)
print("limite de", expr, "em t = 4:", sp.limit(expr, t, 4))

print("\n--- Propriedades: soma, produto e quociente ---")
L, M = 3, -2                           # lim f = 3 e lim g = -2 no mesmo ponto
print("lim (2f - g)        =", 2 * L - M)
print("lim (f^2 + 1)/g     =", sp.Rational(L**2 + 1, M))
print("lim (f - g)/(f + g) =", sp.Rational(L - M, L + M), "(só vale porque f + g não tende a 0)")


def laterais(nome, esquerda, direita, ponto):
    """Compara os limites laterais; o limite existe somente se forem iguais."""
    e = sp.limit(esquerda, x, ponto, "-")
    d = sp.limit(direita, x, ponto, "+")
    conclusao = f"limite = {e}" if e == d else "não existe limite"
    print(f"{nome}: pela esquerda {e}, pela direita {d} -> {conclusao}")


print("\n--- Limites laterais ---")
# g(x) = |x + 1| se x < 1 e sen(x - 1) + 2 se x >= 1
laterais("g em 1", x + 1, sp.sin(x - 1) + 2, 1)
# h(x) = |x - 1|/(1 - x^2): à esquerda |x - 1| = 1 - x; à direita, x - 1
laterais("h em 1", (1 - x) / (1 - x**2), (x - 1) / (1 - x**2), 1)

print("\n--- Achar a para que o limite exista em x = 2 ---")
# g(x) = |x - 2| + 4 se x >= 2 e |x - a| se x < 2: precisamos de |2 - a| = 4
print("a =", sp.solve(sp.Eq(sp.Abs(2 - a), 4), a), " -> limite 4")

u = np.linspace(-3, 1, 200)
v = np.linspace(1, 5, 200)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.3))
ax1.plot(u, np.abs(u + 1), color="tab:blue")
ax1.plot(v, np.sin(v - 1) + 2, color="tab:orange")
ax1.plot(1, 2, "o", color="tab:red")
ax1.set_title("Laterais iguais: o limite em 1 é 2")
u = np.linspace(-0.6, 0.999, 200)
v = np.linspace(1.001, 3, 200)
ax2.plot(u, 1 / (1 + u), color="tab:blue")
ax2.plot(v, -1 / (1 + v), color="tab:orange")
ax2.plot([1, 1], [0.5, -0.5], "o", mfc="white", mec="black", ms=8)
ax2.set(ylim=(-1.5, 2.5), title="Laterais diferentes (1/2 e -1/2): não há limite em 1")
for ax in (ax1, ax2):
    ax.axhline(0, color="black", lw=0.8)
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula18.png"), dpi=120, bbox_inches="tight")
plt.show()
