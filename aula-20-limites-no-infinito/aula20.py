"""Aula 20 - Limites no infinito, assíntotas horizontais e indeterminações."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from sympy import oo

x = sp.symbols("x", real=True)

print("--- Infinito menos infinito é indeterminado ---")
for a in (-3, -4, -5):
    expr = 1 / (x - 3) + a / (x**2 - 2 * x - 3)
    print(f"1/(x - 3) + ({a})/(x^2 - 2x - 3), x -> 3 pela direita: {sp.limit(sp.together(expr), x, 3, '+')}")

print("\n--- Polinômios: manda o termo de maior grau ---")
p = 3 * x**3 - 5 * x**2 - 2 * x - 7
print("p(x) =", p, "| em +oo:", sp.limit(p, x, oo), "| em -oo:", sp.limit(p, x, -oo))
for v in (10, 100, 1000):
    print(f"  p({v})/(3 . {v}^3) = {float(p.subs(x, v) / (3 * v**3)):.6f}   (tende a 1)")


def limite_racional(num, den):
    """Limite de num/den em +oo pela comparação dos graus."""
    num, den = sp.Poly(num, x), sp.Poly(den, x)
    if num.degree() < den.degree():
        return sp.Integer(0)
    razao = num.LC() / den.LC()        # razão dos coeficientes líderes
    return razao if num.degree() == den.degree() else razao * oo


print("\n--- Funções racionais: comparar os graus ---")
for num, den in [(3 * x**3 - 3 * x**2 + 2 * x - 5, 3 - x - 2 * x**2),
                 (3 * x**2 - x + 2, 5 - x**2),
                 (2 * x + 3, 3 * x**2 + x - 4)]:
    print(f"({num})/({den}): pela regra {limite_racional(num, den)}, pelo SymPy {sp.limit(num / den, x, oo)}")

print("\n--- Assíntotas horizontais podem ser duas ---")
f = (10 - 3 * x) / sp.sqrt(x**2 + 4)
print("f(x) =", f, "| em +oo:", sp.limit(f, x, oo), "| em -oo:", sp.limit(f, x, -oo))
# O motivo: raiz de x^2 é |x|, que vale -x quando x é negativo.

# Aplicação: custo fixo de 500 e custo de 2 por unidade. O custo médio tende a 2.
medio = (500 + 2 * x) / x
print("\nCusto médio (500 + 2x)/x quando a produção cresce:", sp.limit(medio, x, oo))

t = np.linspace(-40, 40, 800)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.3))
ax1.plot(t, (10 - 3 * t) / np.sqrt(t**2 + 4))
ax1.axhline(3, color="tab:red", ls="--", label="y = 3 (em -oo)")
ax1.axhline(-3, color="tab:green", ls="--", label="y = -3 (em +oo)")
ax1.set_title(r"$f(x) = (10 - 3x)/\sqrt{x^2 + 4}$")
q = np.linspace(20, 1000, 400)
ax2.plot(q, (500 + 2 * q) / q)
ax2.axhline(2, color="tab:red", ls="--", label="y = 2")
ax2.set(xlabel="unidades produzidas", ylabel="custo médio", ylim=(0, 30), title="O custo médio tende a 2")
for ax in (ax1, ax2):
    ax.grid(alpha=0.3)
    ax.legend()
fig.savefig(Path(__file__).with_name("aula20.png"), dpi=120, bbox_inches="tight")
plt.show()
