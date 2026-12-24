# Aula 18 - Limites laterais e propriedades dos limites

# Estima cada limite lateral num ponto muito próximo e compara os dois.
laterais <- function(nome, f, ponto, passo = 1e-7) {
  e <- f(ponto - passo); d <- f(ponto + passo)
  cat(nome, ": pela esquerda", round(e, 4), ", pela direita", round(d, 4), "->",
      if (abs(e - d) < 1e-4) paste("limite aproximado", round(e, 4)) else "não existe limite", "\n")
}

cat("--- Racionalizar o numerador ---\n")
f <- function(t) (sqrt(2 * t + 1) - 3) / (t^2 - 3 * t - 4)
laterais("(raiz(2t + 1) - 3)/(t^2 - 3t - 4) em 4", f, 4, 1e-6)
cat("Valor exato, multiplicando pelo conjugado: 2/(5 . 6) = 1/15 =", 1 / 15, "\n")

cat("\n--- Propriedades: soma, produto e quociente ---\n")
L <- 3; M <- -2                        # lim f = 3 e lim g = -2 no mesmo ponto
cat("lim (2f - g)        =", 2 * L - M, "\n")
cat("lim (f^2 + 1)/g     =", (L^2 + 1) / M, "\n")
cat("lim (f - g)/(f + g) =", (L - M) / (L + M), "\n")

cat("\n--- Limites laterais ---\n")
g <- function(x) ifelse(x >= 1, sin(x - 1) + 2, abs(x + 1))
h <- function(x) abs(x - 1) / (1 - x^2)
laterais("g em 1", g, 1)
laterais("h em 1", h, 1)

cat("\n--- Achar a para que o limite exista em x = 2 ---\n")
# |x - 2| + 4 se x >= 2 e |x - a| se x < 2: precisamos de |2 - a| = 4
for (a in c(-2, 6)) {
  k <- function(x) ifelse(x >= 2, abs(x - 2) + 4, abs(x - a))
  laterais(paste("a =", a), k, 2)
}

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve(g, -3, 5, n = 500, col = "blue", lwd = 2, ylab = "g(x)", main = "Laterais iguais: limite 2")
  points(1, 2, pch = 19, col = "red")
  curve(h, -0.6, 0.999, xlim = c(-0.6, 3), ylim = c(-1.5, 2.5), col = "blue", lwd = 2, ylab = "h(x)",
        main = "Laterais diferentes: não há limite")
  curve(h, 1.001, 3, add = TRUE, col = "orange", lwd = 2)
  points(c(1, 1), c(0.5, -0.5), pch = 21, bg = "white", cex = 1.4)
}
png("aula18_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
