"""Aula 19 - Limites infinitos e assíntotas verticais."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = sp.symbols("x", real=True)

print("--- 1/x quando x tende a 0 pela direita ---")
for v in (1, 0.5, 0.01, 0.0001):
    print(f"  x = {v:<7} 1/x = {1 / v:g}")

print("\n--- Cuidado: uma tabela curta pode enganar ---")
g = (1 - 2000 * x) / (1000 * x**2)
for v in ("0.1", "0.01", "0.001", "0.0005", "0.0002", "0.0001"):
    print(f"  x = {v:<7} g(x) = {float(g.subs(x, sp.Rational(v))):.1f}")
print("Até 0,001 parecia ir para -oo, mas o limite pela direita é", sp.limit(g, x, 0, "+"))
h = (1000 + x) / (8 * x**2 + sp.Rational(1, 100))
print("Já (1000 + x)/(8x^2 + 0,01) cresce muito, mas tem limite finito:", sp.limit(h, x, 0, "+"))


def assintotas_verticais(f):
    """Candidatos: zeros do denominador simplificado. Mostra os limites laterais em cada um."""
    _, den = sp.fraction(sp.cancel(f))
    for p in sorted(sp.solveset(den, x, sp.S.Reals)):
        print(f"  x = {p}: pela esquerda {sp.limit(f, x, p, '-')}, pela direita {sp.limit(f, x, p, '+')}")


print("\n--- Assíntotas verticais ---")
f1 = (2 * x - 3) / (x**2 - x - 6)
f2 = x / ((x - 1) ** 2 * (x + 2))
f3 = (x**2 - 1) / (x + 1)
for f in (f1, f2, f3):
    print("f(x) =", f)
    assintotas_verticais(f)
print("  Nenhuma: x + 1 se cancela, e o gráfico tem só um furo em x = -1.")


def ramos(ax, f, polos, xmin, xmax, ymax):
    """Desenha cada ramo separado, para não ligar os lados da assíntota."""
    num = sp.lambdify(x, f)
    limites = [xmin, *polos, xmax]
    for ini, fim in zip(limites, limites[1:]):
        t = np.linspace(ini + 1e-3, fim - 1e-3, 600)
        y = num(t)
        ax.plot(t, np.where(np.abs(y) > 3 * ymax, np.nan, y), color="tab:blue")
    for p in polos:
        ax.axvline(p, color="tab:red", ls="--", lw=1)
    ax.axhline(0, color="black", lw=0.8)
    ax.set(xlim=(xmin, xmax), ylim=(-ymax, ymax))
    ax.grid(alpha=0.3)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ramos(ax1, f1, [-2, 3], -7, 8, 6)
ax1.set_title(r"$(2x-3)/(x^2-x-6)$: sinais opostos em cada lado")
ramos(ax2, f2, [-2, 1], -5, 4, 6)
ax2.set_title(r"$x/[(x-1)^2(x+2)]$: em 1, os dois lados vão a $+\infty$")
fig.savefig(Path(__file__).with_name("aula19.png"), dpi=120, bbox_inches="tight")
plt.show()
