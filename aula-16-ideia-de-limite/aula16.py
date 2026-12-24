"""Aula 16 - A ideia de limite: aproximações, velocidade instantânea e translações."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x, t, h = sp.symbols("x t h", real=True)

print("--- Aproximar-se de um ponto: x^2 + 1 quando x tende a 2 ---")
for passo in (0.1, 0.01, 0.001):
    print(f"f({2 - passo}) = {(2 - passo)**2 + 1:.6f}    f({2 + passo}) = {(2 + passo)**2 + 1:.6f}")
print("Limite:", sp.limit(x**2 + 1, x, 2))

print("\n--- Velocidade instantânea como limite das velocidades médias ---")
s = t**2 + 3 * t + 10                 # posição (cm) no instante t (s)
v_media = (s - s.subs(t, 1)) / (t - 1)
print("Velocidade média entre 1 e t:", v_media, "(não existe em t = 1: daria 0/0)")
for instante in (2, 1.5, 1.1, 1.01, 1.001):
    print(f"  de 1 a {instante}: {float(v_media.subs(t, instante)):.4f} cm/s")
print("Fatorando:", sp.factor(v_media), " -> limite em t = 1:", sp.limit(v_media, t, 1), "cm/s")

print("\n--- Custo marginal ---")
c = 300 + sp.Rational(5, 10000) * x**2 - sp.Rational(2, 100) * x   # custo de x sabonetes
aumento = c.subs(x, 1001) - c.subs(x, 1000)
taxa = sp.limit((c - c.subs(x, 1000)) / (x - 1000), x, 1000)
print("c(1000) =", c.subs(x, 1000))
print("Custo de passar de 1000 para 1001 unidades:", float(aumento))
print("Limite da taxa em x = 1000:", float(taxa))

print("\n--- Limites que exigem fatoração ---")
for expr, a in [((x**2 - 9) / (x - 3), 3), ((x**2 + 2 * x - 3) / (x**2 - 3 * x + 2), 1),
                ((x**3 - 8) / (x**2 - 4), 2)]:
    print(f"x -> {a}: {expr} = {sp.factor(expr)}  ->  limite {sp.limit(expr, x, a)}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ts = np.linspace(0, 3, 200)
ax1.plot(ts, ts**2 + 3 * ts + 10, lw=2, label="posição s(t)")
for instante, cor in [(2.5, "tab:orange"), (1.7, "tab:green")]:
    v = float(v_media.subs(t, sp.Rational(str(instante))))
    ax1.plot(ts, 14 + v * (ts - 1), "--", color=cor, label=f"secante até t = {instante} (v = {v:.1f})")
ax1.plot(ts, 14 + 5 * (ts - 1), color="tab:red", label="tangente em t = 1 (v = 5)")
ax1.plot(1, 14, "o", color="black")
ax1.set(xlabel="t (s)", ylabel="s (cm)", title="As secantes tendem à tangente")

# (2x + 3)/(x + 1) = 1/(x + 1) + 2: gráfico de 1/x, uma unidade à esquerda e duas acima
for ini, fim in [(-5, -1.05), (-0.95, 4)]:
    u = np.linspace(ini, fim, 200)
    ax2.plot(u, 1 / (u + 1) + 2, color="tab:blue")
for ini, fim in [(-5, -0.05), (0.05, 4)]:
    u = np.linspace(ini, fim, 200)
    ax2.plot(u, 1 / u, color="gray", ls=":")
ax2.axvline(-1, color="tab:red", ls="--", lw=1)
ax2.axhline(2, color="tab:red", ls="--", lw=1)
ax2.set(ylim=(-6, 8), title="1/x (pontilhado) e (2x + 3)/(x + 1) = 1/(x + 1) + 2")
ax1.legend(fontsize=8)
for ax in (ax1, ax2):
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula16.png"), dpi=120, bbox_inches="tight")
plt.show()
