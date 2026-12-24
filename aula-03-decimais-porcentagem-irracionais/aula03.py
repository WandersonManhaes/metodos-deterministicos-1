"""Aula 3 - Representação decimal, porcentagem e números irracionais."""
from fractions import Fraction
from math import pi, sqrt
from pathlib import Path

import matplotlib.pyplot as plt


def decimal_com_periodo(m, n):
    """Divide m por n como no algoritmo da chave e põe o período entre parênteses."""
    sinal = "-" if m * n < 0 else ""
    m, n = abs(m), abs(n)
    inteiro, resto = divmod(m, n)
    digitos, vistos = "", {}
    while resto and resto not in vistos:      # resto repetido = começo do período
        vistos[resto] = len(digitos)
        d, resto = divmod(resto * 10, n)
        digitos += str(d)
    if not digitos:
        return f"{sinal}{inteiro}"
    if resto:
        i = vistos[resto]
        digitos = f"{digitos[:i]}({digitos[i:]})"
    return f"{sinal}{inteiro},{digitos}"


print("--- Da fração para o decimal (período entre parênteses) ---")
for m, n in [(312, 25), (267, 1000), (1, 3), (8, 33), (-135, 21), (29, 17)]:
    print(f"{m}/{n} = {decimal_com_periodo(m, n)}")

print("\n--- Do decimal para a fração ---")
print("12,48 =", Fraction("12.48"), "   0,267 =", Fraction("0.267"))

print("\n--- Porcentagem ---")
print("32% de 250 =", 0.32 * 250)
print("30 corresponde a 20% de", 30 / 0.20)
print(f"De 15 para 21 toneladas: aumento de {(21 - 15) / 15:.0%}")


def aplicar_taxas(valor, taxas):
    """Aplica variações percentuais sucessivas (ex.: 10 é +10%, -5 é -5%)."""
    for p in taxas:
        valor *= 1 + p / 100
    return valor


print("\n--- Variações sucessivas ---")
print(f"2000 com +10%, +20% e +30%: {aplicar_taxas(2000, [10, 20, 30]):.2f}")
print(f"2000 com -10%, -20% e -30%: {aplicar_taxas(2000, [-10, -20, -30]):.2f}")
print(f"100 com +20% e depois -20%: {aplicar_taxas(100, [20, -20]):.2f}  (não volta a 100)")

# Salário: fixo de 2300 + 3% do que exceder 10000 em vendas, com 10% de descontos.
liquido = 4500
bruto = liquido / 0.90
vendas = (bruto - 2300) / 0.03 + 10000
print(f"Para receber {liquido} líquidos: bruto = {bruto:.2f} e vendas = {vendas:.2f}")

print("\n--- Raiz de 2: aproximação por bisseção ---")
a, b = 1.0, 2.0                       # 1^2 < 2 < 2^2
larguras = []
for _ in range(20):
    meio = (a + b) / 2
    a, b = (meio, b) if meio**2 < 2 else (a, meio)
    larguras.append(b - a)
print(f"{a:.6f} < raiz de 2 < {b:.6f}   (sqrt(2) = {sqrt(2):.6f})")

print("\n--- Pi: polígonos inscritos num círculo de diâmetro 1 (Arquimedes) ---")
lados, lado = 6, 0.5                  # hexágono: lado igual ao raio
ns, perimetros = [], []
while lados <= 96:
    ns.append(lados)
    perimetros.append(lados * lado)
    print(f"{lados:3d} lados: perímetro = {lados * lado:.5f}")
    lado = sqrt((1 - sqrt(1 - lado**2)) / 2)   # lado do polígono com o dobro de lados
    lados *= 2

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(ns, perimetros, "o-", label="perímetro do polígono")
ax.axhline(pi, color="tab:red", ls="--", label="pi")
ax.set(xlabel="número de lados", ylabel="perímetro", xticks=ns,
       title="Polígonos inscritos se aproximam de pi")
ax.legend()
fig.savefig(Path(__file__).with_name("aula03.png"), dpi=120, bbox_inches="tight")
plt.show()
