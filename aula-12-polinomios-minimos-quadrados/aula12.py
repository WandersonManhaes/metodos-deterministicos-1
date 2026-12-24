"""Aula 12 - Funções polinomiais, mínimos quadrados e regiões do plano."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = sp.symbols("x", real=True)

print("--- Função polinomial ---")
p = x**3 - 2 * x**2 - x + 2
print("p(x) =", p, "  grau", sp.degree(p))
print("Forma fatorada:", sp.factor(p), "  raízes:", sorted(sp.solve(p, x)))
print("Tabela:", [(k, int(p.subs(x, k))) for k in range(-2, 4)])


def minimos_quadrados(xs, ys):
    """Reta y = a.x + b que melhor aproxima os pontos, pela fórmula da aula."""
    n = len(xs)
    media_x, media_y = sum(xs) / n, sum(ys) / n
    soma_xy = sum(u * v for u, v in zip(xs, ys))
    soma_x2 = sum(u * u for u in xs)
    a = (soma_xy - n * media_x * media_y) / (soma_x2 - n * media_x**2)
    return a, media_y - a * media_x


print("\n--- Mínimos quadrados ---")
xs, ys = [10, 20, 30, 40], [27, 20, 14, 7]
a, b = minimos_quadrados(xs, ys)
print(f"Pela fórmula: y = {a:.2f}x + {b:.2f}")
print("Conferindo com numpy.polyfit:", np.round(np.polyfit(xs, ys, 1), 2))
print("Erros (valor real - reta):", [round(v - (a * u + b), 2) for u, v in zip(xs, ys)])

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(14, 4.2))
t = np.linspace(-1.6, 2.7, 300)
ax1.plot(t, t**3 - 2 * t**2 - t + 2)
ax1.plot([-1, 1, 2], [0, 0, 0], "o", color="tab:red")
ax1.axhline(0, color="black", lw=0.8)
ax1.set_title(r"$y = x^3 - 2x^2 - x + 2$ e suas raízes")

t = np.linspace(5, 45, 50)
ax2.plot(xs, ys, "o", color="tab:red", label="pontos")
ax2.plot(t, a * t + b, label=f"y = {a:.2f}x + {b:.1f}")
ax2.legend()
ax2.set_title("Reta de mínimos quadrados")

# Região y <= 2x - 1 com 0 <= x <= 2
t = np.linspace(0, 2, 50)
ax3.fill_between(t, 2 * t - 1, -4, alpha=0.4, color="tab:orange")
ax3.plot(t, 2 * t - 1, color="tab:orange")
ax3.axhline(0, color="black", lw=0.8)
ax3.axvline(0, color="black", lw=0.8)
ax3.set(xlim=(-1, 3), ylim=(-4, 4), title=r"$y \leq 2x - 1$ e $0 \leq x \leq 2$")
for ax in (ax1, ax2, ax3):
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula12.png"), dpi=120, bbox_inches="tight")
plt.show()
