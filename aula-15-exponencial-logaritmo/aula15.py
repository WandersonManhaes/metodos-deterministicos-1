"""Aula 15 - As funções exponencial e logaritmo."""
from math import e, factorial, floor, isclose, log, log10
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

print("--- Logaritmo: log_b(x) = y  equivale a  b^y = x ---")
for b, v in [(2, 64), (20, 1), (15, 15), (5, 1 / 25), (25, 125)]:
    y = log(v) / log(b)                # mudança de base
    print(f"log de {v} na base {b} = {y:.4g}   conferindo: {b}^{y:.4g} = {b**y:.4g}")

print("\n--- Propriedades (com x = 8, y = 32, base 2) ---")
x, y = 8, 32
print("log(x.y) = log x + log y?", isclose(log(x * y, 2), log(x, 2) + log(y, 2)))
print("log(x/y) = log x - log y?", isclose(log(x / y, 2), log(x, 2) - log(y, 2)))
print("log(x^5) = 5 . log x?    ", isclose(log(x**5, 2), 5 * log(x, 2)))
print("log(x + y) = log x + log y?", isclose(log(x + y, 2), log(x, 2) + log(y, 2)), "(erro comum!)")

print("\n--- Quantos dígitos tem 2^50? ---")
print("50 . log 2 =", round(50 * log10(2), 4), " ->", floor(50 * log10(2)) + 1, "dígitos")
print("2^50 =", 2**50, "tem", len(str(2**50)), "dígitos")

print("\n--- O número e = 1 + 1/1! + 1/2! + 1/3! + ... ---")
soma = 0.0
for n in range(11):
    soma += 1 / factorial(n)
    if n in (1, 3, 5, 10):
        print(f"até 1/{n}!: {soma:.8f}")
print(f"valor de e: {e:.8f}")

# Aplicação: em quanto tempo um capital dobra a 1% ao mês (juros compostos)?
# C . 1,01^n = 2C  ->  n = log 2 / log 1,01
print(f"\nA 1% ao mês, o capital dobra em {log(2) / log(1.01):.1f} meses")

t = np.linspace(-3, 3, 300)
s = np.linspace(0.01, 8, 400)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.plot(t, 2**t, label=r"$2^x$ (crescente)")
ax1.plot(t, 0.5**t, label=r"$(1/2)^x$ (decrescente)")
ax1.plot(0, 1, "o", color="tab:red")
ax1.set_title("Toda exponencial passa por (0, 1)")
ax2.plot(t, 2**t, label=r"$2^x$")
ax2.plot(s, np.log2(s), label=r"$\log_2 x$")
ax2.plot([-3, 8], [-3, 8], "--", color="gray", label="y = x")
ax2.set(xlim=(-3, 8), ylim=(-3, 8), aspect="equal", title="Funções inversas: simetria em y = x")
for ax in (ax1, ax2):
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.grid(alpha=0.3)
    ax.legend()
fig.savefig(Path(__file__).with_name("aula15.png"), dpi=120, bbox_inches="tight")
plt.show()
