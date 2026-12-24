# Aula 8 - Distância entre pontos do plano e equação do círculo

# d(P, Q) = raiz de (x1 - x2)^2 + (y1 - y2)^2 (Teorema de Pitágoras)
distancia <- function(P, Q) sqrt(sum((P - Q)^2))

cat("--- Distância ---\n")
cat("d((3, 2), (1, 6))    =", distancia(c(3, 2), c(1, 6)), " e 2 . raiz de 5  =", 2 * sqrt(5), "\n")
cat("d((-1, 3), (-7, -7)) =", distancia(c(-1, 3), c(-7, -7)), " e 2 . raiz de 34 =", 2 * sqrt(34), "\n")

# d(P, A) = d(P, B) vira uma reta: a.x + b.y = c
equidistantes <- function(A, B) c(a = 2 * (B[1] - A[1]), b = 2 * (B[2] - A[2]), c = sum(B^2) - sum(A^2))

cat("\n--- Pontos equidistantes de A e B ---\n")
reta <- equidistantes(c(-1, 0), c(-1, 3))
cat("A = (-1, 0), B = (-1, 3):", reta[1], "x +", reta[2], "y =", reta[3], " -> y =", reta[3] / reta[2], "\n")
reta <- equidistantes(c(-1, 0), c(0, -1))
cat("A = (-1, 0), B = (0, -1):", reta[1], "x + (", reta[2], ") y =", reta[3], " -> y = x\n")
reta <- equidistantes(c(-2, 3), c(3, 0))
cat("No eixo y, equidistante de (-2, 3) e (3, 0): ( 0 ,", reta[3] / reta[2], ")\n")

# Completa quadrados em x^2 + y^2 + D.x + E.y + F = 0
centro_e_raio <- function(D, E, F) {
  a <- -D / 2; b <- -E / 2; r2 <- a^2 + b^2 - F
  if (r2 <= 0) stop("A equação não representa um círculo.")
  c(a = a, b = b, r = sqrt(r2))
}
cat("\n--- Círculo ---\n")
cat("x^2 + 2x + y^2 - 3 = 0:\n");  print(centro_e_raio(2, 0, -3))
cat("x^2 + y^2 - 4y - 12 = 0:\n"); print(centro_e_raio(0, -4, -12))

desenhar <- function() {
  par(mfrow = c(1, 2))
  plot(c(3, 1), c(2, 6), type = "b", pch = 19, col = "blue", xlim = c(0, 5), ylim = c(1, 7),
       asp = 1, xlab = "x", ylab = "y", main = "Distância")
  lines(c(3, 1, 1), c(2, 2, 6), lty = 2)
  text(2.7, 4.3, "d = 4.47", col = "blue")
  t <- seq(0, 2 * pi, length.out = 200)
  plot(-2 + 2 * cos(t), 1 + 2 * sin(t), type = "l", col = "red", lwd = 2, asp = 1,
       xlab = "x", ylab = "y", main = "Centro (-2, 1), raio 2")
  points(-2, 1, pch = 19, col = "red")
}
png("aula08_R.png", width = 1200, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
