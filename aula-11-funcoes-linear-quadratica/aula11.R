# Aula 11 - Gráficos: as funções linear afim e quadrática

# Coeficientes de y = a.x + b. O coeficiente a é (variação de y)/(variação de x).
reta_por_dois_pontos <- function(P, Q) {
  if (P[1] == Q[1]) stop("Reta vertical: não é gráfico de função.")
  a <- (Q[2] - P[2]) / (Q[1] - P[1])
  c(a = a, b = P[2] - a * P[1])
}
cat("--- Função linear afim ---\n")
cat("Por (-1, 2) e (0, 5):\n"); print(reta_por_dois_pontos(c(-1, 2), c(0, 5)))
cat("Com a = -2 passando por (3, -1): b =", -1 - (-2) * 3, "\n")

# Raízes, vértice e concavidade de y = a.x^2 + b.x + c
analisar_parabola <- function(a, b, c) {
  delta <- b^2 - 4 * a * c
  raizes <- if (delta < 0) numeric(0) else sort(unique((-b + c(-1, 1) * sqrt(delta)) / (2 * a)))
  list(delta = delta, raizes = raizes, xv = -b / (2 * a), yv = -delta / (4 * a))
}

cat("\n--- Função quadrática ---\n")
parabolas <- list(c(1, -1, -2), c(-1, 2, 0), c(1, 2, 2))
for (p in parabolas) {
  r <- analisar_parabola(p[1], p[2], p[3])
  cat("a =", p[1], " b =", p[2], " c =", p[3], "\n")
  cat("  concavidade para", if (p[1] > 0) "cima" else "baixo", "; delta =", r$delta,
      "; raízes reais:", if (length(r$raizes)) r$raizes else "nenhuma", "\n")
  cat("  vértice (", r$xv, ",", r$yv, "); corta o eixo y em ( 0 ,", p[3], ")\n")
}

desenhar <- function() {
  par(mfrow = c(1, 3))
  for (p in parabolas) {
    r <- analisar_parabola(p[1], p[2], p[3])
    t <- seq(r$xv - 3, r$xv + 3, length.out = 200)
    plot(t, p[1] * t^2 + p[2] * t + p[3], type = "l", col = "blue", lwd = 2, xlab = "x", ylab = "y",
         main = paste0("a = ", p[1], ", b = ", p[2], ", c = ", p[3]))
    abline(h = 0); abline(v = r$xv, lty = 3)
    points(r$xv, r$yv, pch = 19, col = "red")
    points(r$raizes, rep(0, length(r$raizes)), pch = 15, col = "darkgreen")
  }
}
png("aula11_R.png", width = 1400, height = 500, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
