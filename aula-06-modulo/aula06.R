# Aula 6 - Módulo de um número real e inequações modulares

# Definição: |v| = v se v >= 0 e |v| = -v se v < 0 (em R já existe abs())
modulo <- function(v) ifelse(v >= 0, v, -v)

cat("--- Módulo e distância ---\n")
cat("|5| =", modulo(5), "  |-1/2| =", modulo(-1/2), "  |0| =", modulo(0), "\n")
cat("Distância entre -3 e 4 =", modulo(-3 - 4), "\n")

cat("\n--- Desigualdade triangular: |a + b| <= |a| + |b| ---\n")
a <- c(3, -3, -3); b <- c(5, 5, -5)
print(data.frame(a, b, modulo_da_soma = abs(a + b), soma_dos_modulos = abs(a) + abs(b)))

cat("\n--- Centro e raio de (a, b) ---\n")
centro_e_raio <- function(a, b) c(centro = (a + b) / 2, raio = (b - a) / 2)
print(centro_e_raio(-3, 2))

cat("\n--- Inequações modulares ---\n")
# |x - c| < r  equivale a  c - r < x < c + r
menor_que <- function(c, r) {
  if (r <= 0) return("vazio")
  paste0("(", c - r, ", ", c + r, ")")
}
# |x - c| > r  equivale a  x < c - r  ou  x > c + r
maior_que <- function(c, r) {
  if (r < 0) return("todos os reais")
  paste0("(-Inf, ", c - r, ") união (", c + r, ", Inf)")
}
cat("|x + 1| < 5: S =", menor_que(-1, 5), "\n")
cat("|x + 6| < 3: S =", menor_que(-6, 3), "\n")
cat("|x - 1| > 6: S =", maior_que(1, 6), "\n")

cat("\n--- |x + 1| < |x - 1|: mais perto de -1 do que de 1 ---\n")
x <- seq(-3, 3, by = 1)
print(data.frame(x, vale = abs(x + 1) < abs(x - 1)))   # vale para x < 0

desenhar <- function() {
  t <- seq(-9, 7, length.out = 400)
  plot(t, abs(t + 1), type = "l", col = "blue", lwd = 2, xlab = "x", ylab = "",
       main = "|x + 1| < 5: pontos a menos de 5 unidades de -1")
  abline(h = 5, col = "red", lty = 2)
  segments(-6, 0, 4, 0, col = "darkgreen", lwd = 4)
  points(c(-6, 4), c(0, 0), pch = 21, bg = "white", col = "darkgreen", cex = 1.5)
  legend("top", c("y = |x + 1|", "y = 5", "solução"), lwd = 2,
         lty = c(1, 2, 1), col = c("blue", "red", "darkgreen"))
}
png("aula06_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
