"""Aula 4 - Potências, radicais e expressões numéricas."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

print("--- Potências ---")
print("5^3 =", 5**3, "  25^2 =", 25**2, "  5^(-2) =", sp.Rational(5) ** -2)
print("3^2 . 3^5 = 3^7?", 3**2 * 3**5 == 3**7)
print("(2^3)^5 = 2^15?", (2**3) ** 5 == 2**15)
print("(4 . 2)^3 = 4^3 . 2^3?", (4 * 2) ** 3 == 4**3 * 2**3)
# Cuidado: o expoente é calculado antes do sinal de menos.
print("-3^2 =", -(3**2), "  mas (-3)^2 =", (-3) ** 2)

print("\n--- Raízes ---")
print("Raiz de 8 =", sp.sqrt(8))
print("Raiz cúbica de -250 =", sp.real_root(-250, 3))
print("Raiz quinta de -32 =", sp.real_root(-32, 5))
# Em Python, (-8)**(1/3) devolve um número complexo, e não a raiz real -2:
print("(-8)**(1/3) em Python =", (-8) ** (1 / 3))
print("Raiz real correta =", sp.real_root(-8, 3))
print("(-8)^(5/3) =", sp.real_root(-8, 3) ** 5)

print("\n--- Expressões numéricas (ordem: potências, produtos, somas) ---")
print("1^4 - (-2)^4 - (-2)^3 + 0^7 + 32^0 + 8 . 2^2 =",
      1**4 - (-2) ** 4 - (-2) ** 3 + 0**7 + 32**0 + 8 * 2**2)
print("-(-3)^3 - (2^2)^3 =", -((-3) ** 3) - (2**2) ** 3)

print("\n--- Produtos notáveis ---")
a, b = sp.symbols("a b", positive=True)
print("(a + b)^2 =", sp.expand((a + b) ** 2))
print("(a - b)^2 =", sp.expand((a - b) ** 2))
print("(a + b)(a - b) =", sp.expand((a + b) * (a - b)))

print("\n--- Racionalização ---")
for texto, expr in [
    ("(1 - V5)/V5", (1 - sp.sqrt(5)) / sp.sqrt(5)),
    ("V6/(V2 - V3)", sp.sqrt(6) / (sp.sqrt(2) - sp.sqrt(3))),
    ("1/(V5 + V3) - 1/V3", 1 / (sp.sqrt(5) + sp.sqrt(3)) - 1 / sp.sqrt(3)),
]:
    print(f"{texto} = {sp.expand(sp.radsimp(expr))} = {float(expr):.4f}")

print("\n--- Equações com expoentes ---")
x = sp.symbols("x", real=True)
print("5^(3x-2) = 1       -> x =", sp.solve(3 * x - 2, x))         # expoente zero
print("16^(x+2) = 2^(3x-1) -> x =", sp.solve(4 * (x + 2) - (3 * x - 1), x))  # base 2

t = np.linspace(-2, 2, 401)
fig, ax = plt.subplots(figsize=(7, 4.5))
for n in (2, 3, 4, 5):
    ax.plot(t, t**n, label=f"$x^{n}$")
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
ax.set(ylim=(-6, 6), xlabel="x", title="Expoente par: simétrico; expoente ímpar: muda de sinal")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig(Path(__file__).with_name("aula04.png"), dpi=120, bbox_inches="tight")
plt.show()
