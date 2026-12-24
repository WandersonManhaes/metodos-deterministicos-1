# Aula 20 - Limites no infinito, assíntotas horizontais e indeterminações

cat("--- Infinito menos infinito é indeterminado ---\n")
# 1/(x - 3) + a/(x^2 - 2x - 3), com x tendendo a 3 pela direita
passos <- 10^-(1:4)
tab <- sapply(c(-3, -4, -5), function(a) {
  x <- 3 + passos
  1 / (x - 3) + a / (x^2 - 2 * x - 3)
})
colnames(tab) <- c("a=-3", "a=-4", "a=-5")
print(data.frame(x = 3 + passos, tab, check.names = FALSE), digits = 5)
cat("a = -3 vai a +Inf, a = -4 tende a 1/4 e a = -5 vai a -Inf\n")

cat("\n--- Polinômios: manda o termo de maior grau ---\n")
p <- function(x) 3 * x^3 - 5 * x^2 - 2 * x - 7
x <- c(10, 100, 1000)
print(data.frame(x, p_sobre_3x3 = p(x) / (3 * x^3)))   # tende a 1

# Limite de num/den em +Inf. Coeficientes do MAIOR para o menor grau.
limite_racional <- function(num, den) {
  razao <- num[1] / den[1]             # razão dos coeficientes líderes
  if (length(num) < length(den)) 0
  else if (length(num) == length(den)) razao
  else sign(razao) * Inf
}
cat("\n--- Funções racionais: comparar os graus ---\n")
cat("(3x^3 - 3x^2 + 2x - 5)/(-2x^2 - x + 3):", limite_racional(c(3, -3, 2, -5), c(-2, -1, 3)), "\n")
cat("(3x^2 - x + 2)/(-x^2 + 5):             ", limite_racional(c(3, -1, 2), c(-1, 0, 5)), "\n")
cat("(2x + 3)/(3x^2 + x - 4):               ", limite_racional(c(2, 3), c(3, 1, -4)), "\n")

cat("\n--- Assíntotas horizontais podem ser duas ---\n")
f <- function(x) (10 - 3 * x) / sqrt(x^2 + 4)
x <- c(10, 1000, 1e6)
print(data.frame(x, f_de_x = f(x), f_de_menos_x = f(-x)))   # tendem a -3 e a 3

cat("\n--- Custo médio: (500 + 2x)/x ---\n")
medio <- function(x) (500 + 2 * x) / x
print(data.frame(x, custo_medio = medio(x)))   # tende a 2

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve(f, -40, 40, n = 800, col = "blue", lwd = 2, ylab = "f(x)", main = "(10 - 3x)/raiz(x^2 + 4)")
  abline(h = c(3, -3), col = c("red", "darkgreen"), lty = 2)
  curve(medio, 20, 1000, col = "blue", lwd = 2, ylim = c(0, 30), xlab = "unidades", ylab = "custo médio",
        main = "O custo médio tende a 2")
  abline(h = 2, col = "red", lty = 2)
}
png("aula20_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
