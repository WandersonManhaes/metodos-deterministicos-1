"""Aula 7 - Sistema de coordenadas no plano: ponto médio, quadrantes e regiões."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def ponto_medio(a, b):
    """Coordenada do ponto médio entre dois pontos da reta."""
    return (a + b) / 2


def quadrante(x, y):
    if x == 0 and y == 0:
        return "origem"
    if x == 0:
        return "eixo y"
    if y == 0:
        return "eixo x"
    if x > 0:
        return "1o quadrante" if y > 0 else "4o quadrante"
    return "2o quadrante" if y > 0 else "3o quadrante"


print("--- Reta ---")
a, b = -5, 9
m = ponto_medio(a, b)
print(f"Ponto médio de {a} e {b}: {m}  (distâncias: {abs(m - a)} e {abs(b - m)})")

print("\n--- Quadrantes ---")
pontos = {"A": (0, -2), "B": (5, 3), "C": (-1, 2), "D": (-3, 0), "E": (2, -3), "F": (-4, -1)}
for nome, (x, y) in pontos.items():
    print(f"{nome} = ({x}, {y}): {quadrante(x, y)}")

print("\n--- Caminhada: cada trecho soma nas coordenadas (km) ---")
x, y = -1, 2
for direcao, (dx, dy) in [("5 sul", (0, -5)), ("13 leste", (13, 0)),
                          ("2 norte", (0, 2)), ("11 oeste", (-11, 0))]:
    x, y = x + dx, y + dy
    print(f"{direcao:9s} -> ({x}, {y})")

print("\n--- Quadrado a partir de dois vértices opostos ---")
A, C = np.array([2, 3]), np.array([-2, 7])
centro = (A + C) / 2
u = A - centro
v = np.array([-u[1], u[0]])            # u girado de 90 graus
print("Centro:", centro.tolist(), "  Outros vértices:", (centro + v).tolist(), "e", (centro - v).tolist())

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
for nome, (px, py) in pontos.items():
    ax1.plot(px, py, "o", color="tab:blue")
    ax1.annotate(nome, (px, py), xytext=(6, 6), textcoords="offset points")
ax1.set(xlim=(-6, 6), ylim=(-5, 5), title="Pontos no plano")

# Região: 0 <= x <= 2 e y <= x. Testamos a condição em cada ponto de uma malha.
X, Y = np.meshgrid(np.linspace(-1, 3, 400), np.linspace(-3, 3, 400))
regiao = (X >= 0) & (X <= 2) & (Y <= X)
ax2.contourf(X, Y, regiao, levels=[0.5, 1], colors=["tab:orange"], alpha=0.5)
ax2.plot([0, 2], [0, 2], color="tab:orange")
ax2.set(title=r"Região $0 \leq x \leq 2$ e $y \leq x$")
for ax in (ax1, ax2):
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.grid(alpha=0.3)
fig.savefig(Path(__file__).with_name("aula07.png"), dpi=120, bbox_inches="tight")
plt.show()
