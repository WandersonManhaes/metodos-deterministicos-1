# Aula 9 - Equações, inequações e sistemas do primeiro e do segundo grau

cat("--- Equação do primeiro grau: a.x + b = 0 ---\n")
primeiro_grau <- function(a, b) {
  if (a == 0) stop("Com a = 0 a equação não é do primeiro grau.")
  -b / a
}
cat("3x + 5 = 7, ou 3x - 2 = 0: x =", primeiro_grau(3, -2), "\n")
# 2/(3 - x) + 3/2 = 0  ->  4 + 3(3 - x) = 0  ->  -3x + 13 = 0
r <- primeiro_grau(-3, 13)
cat("2/(3 - x) + 3/2 = 0: x =", r, " (conferindo:", round(2 / (3 - r) + 3 / 2, 10), ")\n")

cat("\n--- Sistemas do primeiro grau: matriz dos coeficientes e solve() ---\n")
cat("3x + 2y = 135 e 4x - y = 15: (x, y) =", solve(rbind(c(3, 2), c(4, -1)), c(135, 15)), "\n")
cat("3x - 2y = 1 e -x + y = -2:   (x, y) =", solve(rbind(c(3, -2), c(-1, 1)), c(1, -2)), "\n")

# Raízes reais de a.x^2 + b.x + c = 0
bhaskara <- function(a, b, c) {
  if (a == 0) stop("Com a = 0 a equação não é do segundo grau.")
  delta <- b^2 - 4 * a * c
  if (delta < 0) return(numeric(0))
  sort(unique((-b + c(-1, 1) * sqrt(delta)) / (2 * a)))
}
cat("\n--- Equações do segundo grau ---\n")
for (k in list(c(1, 3, -10), c(1, -3, 0), c(3, 0, -48), c(1, -4, 4), c(1, 0, 9))) {
  raizes <- bhaskara(k[1], k[2], k[3])
  cat("a =", k[1], " b =", k[2], " c =", k[3], " -> ",
      if (length(raizes)) raizes else "sem raízes reais", "\n")
}

cat("\n--- Inequação do segundo grau: a.x^2 + b.x + c < 0, com a > 0 ---\n")
# Com a > 0 a parábola fica abaixo do eixo x entre as raízes.
r <- bhaskara(1, -1, -6)
cat("-x^2 + x > -6 equivale a x^2 - x - 6 < 0: S = (", r[1], ",", r[2], ")\n")
r <- bhaskara(1, -3, -10)
cat("x^2 - 3x > 10: S = (-Inf,", r[1], ") união (", r[2], ", Inf)\n")

cat("\n--- Sistema do segundo grau (substituição) ---\n")
# y = 3x - 1 em x^2 + y = 3  ->  x^2 + 3x - 4 = 0
xs <- bhaskara(1, 3, -4)
ys <- 3 * xs - 1
print(data.frame(x = xs, y = ys, confere = xs^2 + ys == 3))

desenhar <- function() {
  t <- seq(-5, 3, length.out = 300)
  plot(t, 3 - t^2, type = "l", col = "blue", lwd = 2, xlab = "x", ylab = "y",
       main = "A solução do sistema são os pontos de encontro")
  lines(t, 3 * t - 1, col = "orange", lwd = 2)
  points(xs, ys, pch = 19, col = "red")
  text(xs, ys, paste0("(", xs, ", ", ys, ")"), pos = 4)
  legend("bottomright", c("x^2 + y = 3", "3x - y = 1"), col = c("blue", "orange"), lwd = 2)
}
png("aula09_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
