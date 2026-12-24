# Aula 7 - Sistema de coordenadas no plano: ponto médio, quadrantes e regiões

quadrante <- function(x, y) {
  if (x == 0 && y == 0) return("origem")
  if (x == 0) return("eixo y")
  if (y == 0) return("eixo x")
  if (x > 0) { if (y > 0) "1o quadrante" else "4o quadrante" }
  else       { if (y > 0) "2o quadrante" else "3o quadrante" }
}

cat("--- Reta ---\n")
a <- -5; b <- 9
m <- (a + b) / 2
cat("Ponto médio de", a, "e", b, ":", m, " (distâncias:", abs(m - a), "e", abs(b - m), ")\n")

cat("\n--- Quadrantes ---\n")
pontos <- data.frame(nome = LETTERS[1:6], x = c(0, 5, -1, -3, 2, -4), y = c(-2, 3, 2, 0, -3, -1))
pontos$posicao <- mapply(quadrante, pontos$x, pontos$y)
print(pontos)

cat("\n--- Caminhada: 5 sul, 13 leste, 2 norte, 11 oeste (km) ---\n")
dx <- c(0, 13, 0, -11); dy <- c(-5, 0, 2, 0)
print(data.frame(x = -1 + cumsum(dx), y = 2 + cumsum(dy)))   # posição após cada trecho

cat("\n--- Quadrado a partir de dois vértices opostos ---\n")
A <- c(2, 3); C <- c(-2, 7)
centro <- (A + C) / 2
u <- A - centro
v <- c(-u[2], u[1])                    # u girado de 90 graus
cat("Centro: (", centro, ")  Outros vértices: (", centro + v, ") e (", centro - v, ")\n")

desenhar <- function() {
  par(mfrow = c(1, 2))
  plot(pontos$x, pontos$y, pch = 19, col = "blue", xlim = c(-6, 6), ylim = c(-5, 5),
       xlab = "x", ylab = "y", main = "Pontos no plano")
  abline(h = 0, v = 0); text(pontos$x, pontos$y, pontos$nome, pos = 4)
  plot(NA, xlim = c(-1, 3), ylim = c(-3, 3), xlab = "x", ylab = "y",
       main = "0 <= x <= 2 e y <= x")
  polygon(c(0, 2, 2, 0), c(0, 2, -4, -4), col = rgb(1, 0.5, 0, 0.5), border = NA)
  abline(h = 0, v = 0)
}
png("aula07_R.png", width = 1200, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
