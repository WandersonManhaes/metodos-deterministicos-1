"""Aula 13 - Aplicações: demanda, oferta e equilíbrio de mercado."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

P = sp.symbols("P", real=True)

print("--- Demanda linear ---")
# Consumo semanal de carne (kg) de uma família em função do preço (R$/kg)
D = -2 * P + 12
print("D(P) =", D)
for preco in (2.4, 5.8):
    print(f"  P = {preco:.2f} -> D = {float(D.subs(P, preco)):.2f} kg")
print("  A demanda se anula em P =", sp.solve(D, P)[0])

print("\n--- Demanda a partir de dois dados (ingressos de um museu) ---")
a, b = sp.symbols("a b")
s = sp.solve([4 * a + b - 320, 6 * a + b - 240], [a, b])
print(f"D(P) = {s[a]}P + {s[b]}")

print("\n--- Demanda estimada por mínimos quadrados ---")
precos = np.array([20, 40, 60, 80])
demandas = np.array([320, 250, 150, 100])
n = len(precos)
soma_xy, soma_x2 = (precos * demandas).sum(), (precos**2).sum()
coef_a = (soma_xy - n * precos.mean() * demandas.mean()) / (soma_x2 - n * precos.mean() ** 2)
coef_b = demandas.mean() - coef_a * precos.mean()
print(f"soma de xy = {soma_xy}, soma de x^2 = {soma_x2}")
print(f"D(P) = {coef_a:.2f}P + {coef_b:.2f}")
print("Valores na reta:", (coef_a * precos + coef_b).tolist(), " valores observados:", demandas.tolist())


def equilibrio(demanda, oferta):
    """Resolve D = Q e mantém só preço e quantidade positivos."""
    solucoes = [(p, demanda.subs(P, p)) for p in sp.solve(sp.Eq(demanda, oferta), P)]
    return [(p, q) for p, q in solucoes if p > 0 and q > 0]


print("\n--- Equilíbrio de mercado ---")
casos = [(225 - 2 * P, P - 21), (600 - 2 * P, P**2 - 52 * P), (136 - 2 * P, 10 * P - 80)]
for dem, of in casos:
    pe, qe = equilibrio(dem, of)[0]
    print(f"D = {dem}, Q = {of}  ->  preço {pe}, quantidade {qe}  (oferta no preço: {of.subs(P, pe)})")

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
for ax, (dem, of), faixa in zip(axes, casos, [(21, 112), (52, 75)]):
    t = np.linspace(*faixa, 200)
    ax.plot(t, sp.lambdify(P, dem)(t), label=f"demanda: {dem}")
    ax.plot(t, sp.lambdify(P, of)(t), label=f"oferta: {sp.sstr(of).replace('**', '^')}")
    pe, qe = equilibrio(dem, of)[0]
    ax.plot(pe, qe, "o", color="tab:red")
    ax.annotate(f"equilíbrio ({pe}, {qe})", (float(pe), float(qe)), xytext=(8, 10), textcoords="offset points")
    ax.set(xlabel="preço P", ylabel="quantidade")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
fig.savefig(Path(__file__).with_name("aula13.png"), dpi=120, bbox_inches="tight")
plt.show()
