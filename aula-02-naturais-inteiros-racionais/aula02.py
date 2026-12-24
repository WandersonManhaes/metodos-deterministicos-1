"""Aula 2 - Números naturais, inteiros e racionais."""
from fractions import Fraction
from math import floor
from pathlib import Path

import matplotlib.pyplot as plt

print("--- Inteiros: sinais e ordem das operações ---")
print("-6 + (-43) =", -6 + (-43))
print("-63 + 43   =", -63 + 43)
print("(-63) . 43 =", (-63) * 43)
print("(-3) . (-4) =", (-3) * (-4))
# A multiplicação vem antes da soma; os parênteses mudam o resultado.
print("9 - 2 . 3 . 9 - 2 . 3     =", 9 - 2 * 3 * 9 - 2 * 3)
print("(9 - 2 . 3) . (9 - 2 . 3) =", (9 - 2 * 3) * (9 - 2 * 3))

print("\n--- Racionais: Fraction guarda a fração exata e já simplificada ---")
print("3/9 simplificada =", Fraction(3, 9))
print("-2/3 + 8/5   =", Fraction(-2, 3) + Fraction(8, 5))
print("5/7 . (-2/3) =", Fraction(5, 7) * Fraction(-2, 3))
print("2/3 : 1/5    =", Fraction(2, 3) / Fraction(1, 5))


def equivalentes(m, n, p, q):
    """m/n = p/q se, e somente se, m.q = p.n."""
    return m * q == p * n


print("\n--- Frações equivalentes ---")
print("2/3 = 7/11?", equivalentes(2, 3, 7, 11))
print("5/(-3) = -10/6?", equivalentes(5, -3, -10, 6))


def parte_inteira_e_resto(r):
    """Escreve r = k + f, com k inteiro e 0 <= f < 1 (localiza r na reta)."""
    k = floor(r)
    return k, r - k


print("\n--- Localização na reta ---")
for r in (Fraction(153, 4), Fraction(-127, 5), Fraction(73, 4)):
    k, f = parte_inteira_e_resto(r)
    print(f"{r} = {k} + {f}  -> fica entre {k} e {k + 1}")

print("\n--- Ordem ---")
numeros = [Fraction(3, 6), Fraction(-12, 5), Fraction(9, 13), Fraction(19, -5)]
print("Ordem crescente:", " < ".join(str(r) for r in sorted(numeros)))

# Problema: num grupo, 1/6 são ingleses, 1/2 são franceses e os 10 restantes, americanos.
resto = 1 - (Fraction(1, 6) + Fraction(1, 2))
print("\nFração de americanos:", resto, "-> total de turistas:", 10 / resto)

fig, ax = plt.subplots(figsize=(8, 2))
ax.axhline(0, color="black", lw=1)
for k in range(-5, 3):
    ax.plot([k, k], [-0.08, 0.08], color="black")
    ax.text(k, -0.3, str(k), ha="center")
for i, r in enumerate(sorted(numeros)):     # alturas alternadas para os rótulos não se cobrirem
    ax.plot(float(r), 0, "o", color="tab:red")
    ax.text(float(r), 0.2 + 0.2 * (i % 2), str(r), ha="center", color="tab:red")
ax.set(xlim=(-5.3, 2.3), ylim=(-0.6, 0.6), title="Números racionais na reta")
ax.axis("off")
fig.savefig(Path(__file__).with_name("aula02.png"), dpi=120, bbox_inches="tight")
plt.show()
