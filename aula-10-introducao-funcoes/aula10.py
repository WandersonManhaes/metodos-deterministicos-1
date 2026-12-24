"""Aula 10 - Introdução às funções: conceito, imagem, operações e domínio."""
from pathlib import Path

import matplotlib.pyplot as plt
import sympy as sp
from sympy.calculus.util import continuous_domain

x = sp.symbols("x", real=True)


def e_funcao(pares, dominio):
    """Uma relação é função se cada x do domínio aparece uma única vez como origem."""
    origens = [a for a, _ in pares]
    return sorted(origens) == sorted(dominio)


print("--- O que é (e o que não é) uma função ---")
A = [1, 2, 3]
print("{(1,1), (2,3), (3,5)}:", e_funcao([(1, 1), (2, 3), (3, 5)], A))
print("{(1,0), (1,1), (2,3), (3,5)}:", e_funcao([(1, 0), (1, 1), (2, 3), (3, 5)], A), "(do 1 saem duas flechas)")
print("{(1,1), (2,3)}:", e_funcao([(1, 1), (2, 3)], A), "(o 3 ficou sem imagem)")

print("\n--- Imagem ---")
print("f(x) = 2x - 1 em {1, 2, 3}: imagem", {2 * a - 1 for a in A})
print("g(x) = x^2 + 1 em {-1, 0, 1}: imagem", {a**2 + 1 for a in (-1, 0, 1)}, "(-1 e 1 têm a mesma imagem)")

print("\n--- Operações entre funções ---")
f, g = -2 * x, x**2 + 1
print("f(x) =", f, "  g(x) =", g)
print("soma:     ", sp.factor(f + g))
print("produto:  ", sp.expand(f * g))
print("quociente:", f / g)

print("\n--- Domínio de funções dadas só pela fórmula ---")
# Regras: denominador diferente de zero e radicando de raiz par maior ou igual a zero.
exemplos = {
    "raiz(x - 3)": sp.sqrt(x - 3),
    "raiz(1 - 2x)/(x + 6)": sp.sqrt(1 - 2 * x) / (x + 6),
    "x/(x^2 - 6)": x / (x**2 - 6),
    "(2 - x)/raiz(x^2 - 2x - 3)": (2 - x) / sp.sqrt(x**2 - 2 * x - 3),
}
for texto, expr in exemplos.items():
    print(f"{texto:28s} D =", continuous_domain(expr, x, sp.S.Reals))

# Uma tabela também define uma função: ano -> inflação anual no Brasil (%).
# Valores da tabela da Aula 10 da apostila (IPC, 1990 a 1995).
inflacao = {1990: 1585.18, 1991: 475.10, 1992: 1149.06, 1993: 2489.11, 1994: 929.32, 1995: 21.98}
print("\nInflação em 1993: f(1993) =", inflacao[1993])

fig, ax = plt.subplots(figsize=(7, 4))
barras = ax.bar([str(a) for a in inflacao], inflacao.values(), color="tab:cyan")
ax.bar_label(barras, fmt="%.2f", fontsize=9)
ax.set(ylabel="inflação (%)", title="Uma função dada por tabela: ano e inflação")
fig.savefig(Path(__file__).with_name("aula10.png"), dpi=120, bbox_inches="tight")
plt.show()
