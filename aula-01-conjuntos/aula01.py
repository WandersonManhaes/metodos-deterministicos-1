"""Aula 1 - Conjuntos: pertinência, operações e número de elementos."""
from itertools import product
from pathlib import Path

import matplotlib.pyplot as plt

# Em Python, um conjunto (set) é escrito entre chaves, como no quadro.
A = {"a", "b", "c", "d", "e"}
B = {"a", "e", "i"}
C = {"f", "g"}


def mostrar(nome, conjunto):
    """Imprime o conjunto em ordem alfabética (um set não tem ordem própria)."""
    print(f"{nome} = {{{', '.join(str(x) for x in sorted(conjunto))}}}")


print("--- Pertinência e inclusão ---")
print("a pertence a A?", "a" in A)
print("i pertence a A?", "i" in A)
print("{a, e} está contido em A?", {"a", "e"} <= A)
print("B está contido em A?", B <= A)
print("O conjunto vazio está contido em A?", set() <= A)

print("\n--- Operações ---")
mostrar("A união B", A | B)
mostrar("A interseção B", A & B)
mostrar("A - B", A - B)
mostrar("B - A", B - A)
print("B x C =", sorted(product(B, C)))

print("\n--- Complementar em relação a um universo U ---")
U = set("abcdefghi")
mostrar("Complementar de A", U - A)

print("\n--- Número de elementos ---")
print("n(A) + n(B) - n(A inter B) =", len(A) + len(B) - len(A & B))
print("n(A união B)               =", len(A | B))
print("n(B x C) = n(B) . n(C)     =", len(set(product(B, C))), "=", len(B) * len(C))

# Problema: numa turma de 40 alunos, 25 leem o jornal X, 18 leem o Y e 9 leem os dois.
turma, n_x, n_y, n_ambos = 40, 25, 18, 9
ao_menos_um = n_x + n_y - n_ambos
print("\nLeem ao menos um jornal:", ao_menos_um)
print("Não leem nenhum:", turma - ao_menos_um)

# Diagrama de Venn de A e B
fig, ax = plt.subplots(figsize=(7, 4))
ax.add_patch(plt.Circle((-1, 0), 1.7, color="tab:blue", alpha=0.35))
ax.add_patch(plt.Circle((1, 0), 1.7, color="tab:orange", alpha=0.35))
ax.text(-1.7, 0, "\n".join(sorted(A - B)), ha="center", va="center", fontsize=14)
ax.text(0, 0, "\n".join(sorted(A & B)), ha="center", va="center", fontsize=14)
ax.text(1.7, 0, "\n".join(sorted(B - A)), ha="center", va="center", fontsize=14)
ax.text(-2.4, 1.6, "A", fontsize=16)
ax.text(2.2, 1.6, "B", fontsize=16)
ax.set(xlim=(-3.2, 3.2), ylim=(-2, 2.2), aspect="equal", title="Diagrama de Venn de A e B")
ax.axis("off")
fig.savefig(Path(__file__).with_name("aula01.png"), dpi=120, bbox_inches="tight")
plt.show()
