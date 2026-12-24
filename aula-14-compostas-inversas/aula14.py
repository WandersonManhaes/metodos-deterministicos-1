"""Aula 14 - Funções compostas, inversas e monótonas."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x, y = sp.symbols("x y", real=True)

print("--- Composição: (g o f)(x) = g(f(x)) ---")
f, g = x - 2, x**3
print("f(x) =", f, "  g(x) =", g)
print("g(f(x)) =", sp.expand(g.subs(x, f)))
print("f(g(x)) =", sp.expand(f.subs(x, g)), "  (a ordem importa)")

print("\n--- Descobrir g sabendo f(x) = 3x + 2 e g(f(x)) = x^2 - x + 1 ---")
x_em_y = sp.solve(sp.Eq(y, 3 * x + 2), x)[0]
print("x =", x_em_y, " ->  g(y) =", sp.factor((x**2 - x + 1).subs(x, x_em_y)))


def classificar(funcao, B):
    """Classifica uma função finita, dada como dicionário x -> f(x), com contradomínio B."""
    imagens = list(funcao.values())
    injetora = len(set(imagens)) == len(imagens)
    sobrejetora = set(imagens) == set(B)
    return injetora, sobrejetora, injetora and sobrejetora


print("\n--- Injetora, sobrejetora, bijetora ---")
for nome, funcao, B in [
    ("5->1, 6->1, 7->2 em {1, 2}", {5: 1, 6: 1, 7: 2}, {1, 2}),
    ("5->1, 6->2, 7->3 em {1, 2, 3, 4}", {5: 1, 6: 2, 7: 3}, {1, 2, 3, 4}),
    ("5->1, 6->2, 7->3 em {1, 2, 3}", {5: 1, 6: 2, 7: 3}, {1, 2, 3}),
]:
    i, s, b = classificar(funcao, B)
    print(f"{nome:34s} injetora: {i}  sobrejetora: {s}  tem inversa: {b}")


def inversa(expr):
    """Isola x em y = f(x) e troca o nome da variável."""
    return [sp.simplify(sol.subs(y, x)) for sol in sp.solve(sp.Eq(y, expr), x)]


print("\n--- Função inversa ---")
for expr in (3 * x + 2, 1 / x, (2 * x - 3) / (x + 4)):
    inv = inversa(expr)[0]
    print(f"f(x) = {expr}  ->  inversa: {inv}   f(inversa(x)) = {sp.simplify(expr.subs(x, inv))}")
# x^2 - 6x + 8 só tem inversa se restringirmos o domínio (aqui, x > 3).
raiz = [r for r in sp.solve(x**2 - 6 * x + 8 - 3, x) if r > 3]
print("f(x) = x^2 - 6x + 8, com x > 3: inversa de 3 =", raiz[0])

print("\n--- Crescimento de h em cada trecho ---")


def h(v):
    return 2 if v <= -2 else (-v if v <= 0 else v**2)


for a, b in [(-5, -2), (-1.9, 0), (0.1, 3)]:
    valores = [h(v) for v in np.linspace(a, b, 50)]
    d = np.diff(valores)
    tipo = "constante" if np.allclose(d, 0) else "crescente" if (d > 0).all() else "decrescente"
    print(f"de {a} a {b}: {tipo}")

t = np.linspace(0, 3, 200)
fig, ax = plt.subplots(figsize=(5.5, 5.5))
ax.plot(t, t**2, label=r"$f(x) = x^2$")
ax.plot(t, np.sqrt(t), label=r"$f^{-1}(x) = \sqrt{x}$")
ax.plot(t, t, "--", color="gray", label="y = x")
ax.plot([1.5, 2.25], [2.25, 1.5], "o:", color="tab:red")
ax.set(xlim=(0, 3), ylim=(0, 3), aspect="equal", title="Gráficos simétricos em relação a y = x")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig(Path(__file__).with_name("aula14.png"), dpi=120, bbox_inches="tight")
plt.show()
