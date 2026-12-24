"""Aula 17 - Limites de funções: indeterminações, unicidade e localidade."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x, a = sp.symbols("x a", real=True)


def tabela(f, ponto, passos=(0.1, 0.01, 0.001)):
    """Mostra f à esquerda e à direita do ponto, cada vez mais perto."""
    for p in passos:
        print(f"  {ponto - p:<8g} f = {f(ponto - p):<12.6f} {ponto + p:<8g} f = {f(ponto + p):.6f}")


print("--- O limite não depende do valor da função no ponto ---")
print("f(x) = (raiz de x - raiz de 2)/(x - 2), com f(2) = 1")
tabela(lambda v: (np.sqrt(v) - np.sqrt(2)) / (v - 2), 2)
lim = sp.limit((sp.sqrt(x) - sp.sqrt(2)) / (x - 2), x, 2)
print("Limite em 2:", lim, "=", round(float(lim), 6), " (diferente de f(2) = 1)")

print("\n--- Fatorar para resolver 0/0 ---")
exemplos = [
    ((x**2 - 1) / (x**2 - 3 * x + 2), 1),
    ((x**2 - 3 * x - 4) / (x**2 - 16), 4),
    ((x - 1) / (sp.sqrt(x) - 1), 1),
    ((x - 1) / (sp.cbrt(x) - 1), 1),
]
for expr, p in exemplos:
    print(f"x -> {p}: {expr}  ->  {sp.limit(expr, x, p)}")

print("\n--- Quando o limite não existe: (1 - x)/|x - 1| em x = 1 ---")
tabela(lambda v: (1 - v) / abs(v - 1), 1)
print("  À esquerda sempre 1, à direita sempre -1: os valores não se aproximam de um único número.")

print("\n--- Vizinhança de raio r: 0 < |x - a| < r ---")
r = sp.Rational(1, 100)
print("|x^2 - 4| < 1/100 perto de 2 vale para x em",
      sp.solveset(sp.Abs(x**2 - 4) < r, x, sp.Interval(1, 3)))

print("\n--- Achar a para que o limite exista ---")
# (x^2 + a.x - 6)/(x - 2) só tem limite finito em 2 se o numerador também se anular em 2.
num = x**2 + a * x - 6
va = sp.solve(num.subs(x, 2), a)[0]
print("a =", va, " -> limite =", sp.limit(num.subs(a, va) / (x - 2), x, 2))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.3))
t = np.concatenate([np.linspace(0, 1.999, 300), np.linspace(2.001, 6, 300)])
ax1.plot(t, (np.sqrt(t) - np.sqrt(2)) / (t - 2))
ax1.plot(2, np.sqrt(2) / 4, "o", mfc="white", mec="tab:blue", ms=8, label="limite: 0,354")
ax1.plot(2, 1, "o", color="tab:red", label="f(2) = 1")
ax1.set(ylim=(0, 1.2), title="O limite existe e é diferente de f(2)")
ax1.legend()
ax2.plot([-1, 1], [1, 1], color="tab:blue")
ax2.plot([1, 3], [-1, -1], color="tab:blue")
ax2.plot([1, 1], [1, -1], "o", mfc="white", mec="tab:blue", ms=8)
ax2.set(ylim=(-2, 2), title="(1 - x)/|x - 1|: não há limite em 1")
for ax in (ax1, ax2):
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula17.png"), dpi=120, bbox_inches="tight")
plt.show()
