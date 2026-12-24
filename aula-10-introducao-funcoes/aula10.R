# Aula 10 - Introdução às funções: conceito, imagem, operações e domínio

# Uma relação é função se cada x do domínio aparece uma única vez como origem.
e_funcao <- function(origens, dominio) identical(sort(origens), sort(dominio))

cat("--- O que é (e o que não é) uma função ---\n")
A <- c(1, 2, 3)
cat("{(1,1), (2,3), (3,5)}:", e_funcao(c(1, 2, 3), A), "\n")
cat("{(1,0), (1,1), (2,3), (3,5)}:", e_funcao(c(1, 1, 2, 3), A), "(do 1 saem duas flechas)\n")
cat("{(1,1), (2,3)}:", e_funcao(c(1, 2), A), "(o 3 ficou sem imagem)\n")

cat("\n--- Imagem ---\n")
f <- function(x) 2 * x - 1
g <- function(x) x^2 + 1
cat("f(x) = 2x - 1 em {1, 2, 3}: imagem", unique(f(A)), "\n")
cat("g(x) = x^2 + 1 em {-1, 0, 1}: imagem", unique(g(c(-1, 0, 1))), "\n")

cat("\n--- Operações entre funções: o resultado é outra função ---\n")
f <- function(x) -2 * x
soma      <- function(x) f(x) + g(x)
produto   <- function(x) f(x) * g(x)
quociente <- function(x) f(x) / g(x)      # g(x) nunca é zero
x <- -2:2
print(data.frame(x, f = f(x), g = g(x), soma = soma(x), produto = produto(x), quociente = quociente(x)))

cat("\n--- Domínio: testamos a condição de existência em alguns pontos ---\n")
# raiz(1 - 2x)/(x + 6) exige 1 - 2x >= 0 e x + 6 diferente de 0
no_dominio <- function(x) 1 - 2 * x >= 0 & x + 6 != 0
x <- c(-10, -6, 0, 0.5, 1)
print(data.frame(x, pertence_ao_dominio = no_dominio(x)))

# Uma tabela também define uma função: ano -> inflação anual no Brasil (%).
# Valores da tabela da Aula 10 da apostila (IPC, 1990 a 1995).
inflacao <- c("1990" = 1585.18, "1991" = 475.10, "1992" = 1149.06,
              "1993" = 2489.11, "1994" = 929.32, "1995" = 21.98)
cat("\nInflação em 1993: f(1993) =", inflacao["1993"], "\n")

desenhar <- function() {
  pos <- barplot(inflacao, col = "lightblue", ylim = c(0, 2800), ylab = "inflação (%)",
                 main = "Uma função dada por tabela: ano e inflação")
  text(pos, inflacao + 90, inflacao, cex = 0.8)
}
png("aula10_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
