# Aula 17 - Limites de funções: indeterminações, unicidade e localidade

# Mostra f à esquerda e à direita do ponto, cada vez mais perto.
tabela <- function(f, ponto, passos = 10^-(1:5)) {
  print(data.frame(passo = passos, esquerda = f(ponto - passos), direita = f(ponto + passos)), digits = 7)
}

cat("--- O limite não depende do valor da função no ponto ---\n")
f <- function(x) ifelse(x == 2, 1, (sqrt(x) - sqrt(2)) / (x - 2))
cat("f(2) =", f(2), "\n")
tabela(f, 2)
cat("Fatorando x - 2 = (raiz x - raiz 2)(raiz x + raiz 2), o limite é 1/(2 . raiz 2) =", 1 / (2 * sqrt(2)), "\n")

cat("\n--- Fatorar para resolver 0/0 ---\n")
cat("(x^2 - 1)/(x^2 - 3x + 2) em 1: simplifica para (x + 1)/(x - 2), limite -2\n")
tabela(function(x) (x^2 - 1) / (x^2 - 3 * x + 2), 1)
cat("(x^2 - 3x - 4)/(x^2 - 16) em 4: simplifica para (x + 1)/(x + 4), limite 5/8 =", 5 / 8, "\n")
tabela(function(x) (x^2 - 3 * x - 4) / (x^2 - 16), 4)

cat("\n--- Quando o limite não existe: (1 - x)/|x - 1| em x = 1 ---\n")
tabela(function(x) (1 - x) / abs(x - 1), 1)
cat("À esquerda sempre 1, à direita sempre -1: não há um único valor.\n")

cat("\n--- Achar a para que o limite exista ---\n")
# (x^2 + a.x - 6)/(x - 2): o numerador precisa se anular em 2, logo 4 + 2a - 6 = 0
a <- (6 - 4) / 2
cat("a =", a, "\n")
tabela(function(x) (x^2 + a * x - 6) / (x - 2), 2)

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve((sqrt(x) - sqrt(2)) / (x - 2), 0, 6, n = 500, col = "blue", lwd = 2, ylim = c(0, 1.2),
        ylab = "f(x)", main = "O limite é diferente de f(2)")
  points(2, sqrt(2) / 4, pch = 21, bg = "white", col = "blue", cex = 1.4)
  points(2, 1, pch = 19, col = "red")
  plot(NA, xlim = c(-1, 3), ylim = c(-2, 2), xlab = "x", ylab = "", main = "(1 - x)/|x - 1|")
  segments(c(-1, 1), c(1, -1), c(1, 3), c(1, -1), col = "blue", lwd = 2)
  points(c(1, 1), c(1, -1), pch = 21, bg = "white", col = "blue", cex = 1.4)
}
png("aula17_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
