# Aula 12 - Funções polinomiais, mínimos quadrados e regiões do plano

cat("--- Função polinomial ---\n")
p <- function(x) x^3 - 2 * x^2 - x + 2
print(data.frame(x = -2:3, p = p(-2:3)))
# polyroot() recebe os coeficientes do menor para o maior grau.
r <- polyroot(c(2, -1, -2, 1))
cat("Raízes:", sort(round(Re(r), 6)), " (parte imaginária:", max(abs(round(Im(r), 6))), ")\n")

# Reta y = a.x + b que melhor aproxima os pontos, pela fórmula da aula
minimos_quadrados <- function(x, y) {
  n <- length(x)
  a <- (sum(x * y) - n * mean(x) * mean(y)) / (sum(x^2) - n * mean(x)^2)
  c(a = a, b = mean(y) - a * mean(x))
}
cat("\n--- Mínimos quadrados ---\n")
x <- c(10, 20, 30, 40); y <- c(27, 20, 14, 7)
print(data.frame(x, y, xy = x * y, x2 = x^2))
m <- minimos_quadrados(x, y)
cat("Pela fórmula: y =", m["a"], "x +", m["b"], "\n")
cat("Conferindo com lm():", rev(coef(lm(y ~ x))), "\n")
cat("Erros (valor real - reta):", round(y - (m["a"] * x + m["b"]), 2), "\n")

desenhar <- function() {
  par(mfrow = c(1, 3))
  curve(p, -1.6, 2.7, col = "blue", lwd = 2, main = "x^3 - 2x^2 - x + 2", ylab = "y")
  abline(h = 0); points(c(-1, 1, 2), c(0, 0, 0), pch = 19, col = "red")
  plot(x, y, pch = 19, col = "red", main = "Reta de mínimos quadrados")
  abline(m["b"], m["a"], col = "blue", lwd = 2)
  plot(NA, xlim = c(-1, 3), ylim = c(-4, 4), xlab = "x", ylab = "y",
       main = "y <= 2x - 1 e 0 <= x <= 2")
  polygon(c(0, 2, 2, 0), c(-1, 3, -4.4, -4.4), col = rgb(1, 0.5, 0, 0.4), border = NA)
  abline(h = 0, v = 0)
}
png("aula12_R.png", width = 1400, height = 500, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
