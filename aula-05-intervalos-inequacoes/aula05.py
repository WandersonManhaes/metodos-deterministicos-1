"""Aula 5 - Números reais: ordem, intervalos e inequações do primeiro grau."""
from pathlib import Path

import matplotlib.pyplot as plt
import sympy as sp
from sympy import Interval, oo

x = sp.symbols("x", real=True)

print("--- Propriedades da ordem ---")
a, b = -250, -32
print("a < b?", a < b)
print("Multiplicando por 2 (positivo):  2a < 2b?", 2 * a < 2 * b)
print("Multiplicando por -2 (negativo): -2a > -2b?", -2 * a > -2 * b, "(a desigualdade inverte)")

print("\n--- Ordem crescente ---")
numeros = [sp.Rational(-1, 2), sp.Rational(-3, 4), sp.sqrt(2), sp.Rational(7, 5)]
print(" < ".join(str(n) for n in sorted(numeros)))

print("\n--- Operações com intervalos ---")
# Interval.open(a, b) = (a, b); Interval(a, b) = [a, b]; Ropen = [a, b); Lopen = (a, b]
print("[2, 3] inter [3, 7)      =", Interval(2, 3) & Interval.Ropen(3, 7))
print("(-1, 2) inter (0, 5)     =", Interval.open(-1, 2) & Interval.open(0, 5))
print("[-6, 0) inter [-2, 5]    =", Interval.Ropen(-6, 0) & Interval(-2, 5))
print("(-oo, 1) inter (-1, +oo) =", Interval.open(-oo, 1) & Interval.open(-1, oo))
print("R - (1, +oo)             =", sp.S.Reals - Interval.open(1, oo))
print("(No SymPy, 'open' quer dizer aberto; Ropen é aberto à direita e Lopen, à esquerda.)")

print("\n--- Inequações do primeiro grau ---")
for ineq in (6 - 2 * x <= 8 * x, 2 * x < -7, -13 * x < -5, x - 12 < -9):
    print(f"{ineq}  ->  S =", sp.solveset(ineq, x, sp.S.Reals))

# Problema: um plano cobra 40 fixos + 0,50 por minuto; outro cobra 1,30 por minuto.
minutos = sp.solveset(40 + sp.Rational(1, 2) * x < sp.Rational(13, 10) * x, x, sp.S.Reals)
print("\nO plano com taxa fixa compensa para minutos em", minutos)

intervalos = [  # (nome, início, fim, início fechado?, fim fechado?)
    ("(-3, -2)", -3, -2, False, False),
    ("[-1, 0)", -1, 0, True, False),
    ("(1, 2]", 1, 2, False, True),
    ("[3, 7/2]", 3, 3.5, True, True),
]
fig, ax = plt.subplots(figsize=(8, 2.5))
ax.axhline(0, color="black", lw=1)
for nome, ini, fim, f_ini, f_fim in intervalos:
    ax.plot([ini, fim], [0, 0], color="tab:blue", lw=4)
    for ponto, fechado in ((ini, f_ini), (fim, f_fim)):
        ax.plot(ponto, 0, "o", ms=9, mec="tab:blue", mfc="tab:blue" if fechado else "white", zorder=3)
    ax.text((ini + fim) / 2, 0.25, nome, ha="center", color="tab:blue")
ax.set(xlim=(-4, 4.5), ylim=(-0.4, 0.6), yticks=[], xticks=range(-4, 5),
       title="Bolinha cheia: extremo incluído; vazia: extremo excluído")
fig.savefig(Path(__file__).with_name("aula05.png"), dpi=120, bbox_inches="tight")
plt.show()
