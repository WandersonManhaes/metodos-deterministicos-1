# Aula 13 - Aplicações: demanda, oferta e equilíbrio de mercado

cat("--- Demanda linear ---\n")
# Consumo semanal de carne (kg) de uma família em função do preço (R$/kg)
D <- function(P) -2 * P + 12
for (P in c(2.4, 5.8)) cat("  P =", P, "-> D =", D(P), "kg\n")

cat("\n--- Demanda a partir de dois dados (ingressos de um museu) ---\n")
s <- solve(rbind(c(4, 1), c(6, 1)), c(320, 240))
cat("D(P) =", s[1], "P +", s[2], "\n")

cat("\n--- Demanda estimada por mínimos quadrados ---\n")
preco <- c(20, 40, 60, 80); demanda <- c(320, 250, 150, 100)
n <- length(preco)
a <- (sum(preco * demanda) - n * mean(preco) * mean(demanda)) / (sum(preco^2) - n * mean(preco)^2)
b <- mean(demanda) - a * mean(preco)
cat("soma de xy =", sum(preco * demanda), "  soma de x^2 =", sum(preco^2), "\n")
cat("D(P) =", a, "P +", b, "\n")
cat("Conferindo com lm():", rev(coef(lm(demanda ~ preco))), "\n")

# Equilíbrio: raiz de D(P) - Q(P) num intervalo em que a diferença muda de sinal
equilibrio <- function(D, Q, faixa) {
  P <- uniroot(function(p) D(p) - Q(p), faixa, tol = 1e-10)$root
  c(preco = round(P, 4), quantidade = round(D(P), 4))
}
cat("\n--- Equilíbrio de mercado ---\n")
D1 <- function(P) 225 - 2 * P; Q1 <- function(P) P - 21
D2 <- function(P) 600 - 2 * P; Q2 <- function(P) P^2 - 52 * P
D3 <- function(P) 136 - 2 * P; Q3 <- function(P) 10 * P - 80
e1 <- equilibrio(D1, Q1, c(21, 112)); e2 <- equilibrio(D2, Q2, c(52, 300))
cat("D = 225 - 2P e Q = P - 21:\n");      print(e1)
cat("D = 600 - 2P e Q = P^2 - 52P:\n");   print(e2)
cat("D = 136 - 2P e Q = 10P - 80:\n");    print(equilibrio(D3, Q3, c(8, 68)))

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve(D1, 21, 112, col = "blue", lwd = 2, xlab = "preço P", ylab = "quantidade", main = "Caso 1")
  curve(Q1, add = TRUE, col = "orange", lwd = 2)
  points(e1[1], e1[2], pch = 19, col = "red")
  legend("topright", c("demanda", "oferta"), col = c("blue", "orange"), lwd = 2)
  curve(Q2, 52, 75, col = "orange", lwd = 2, xlab = "preço P", ylab = "quantidade", main = "Caso 2")
  curve(D2, add = TRUE, col = "blue", lwd = 2)
  points(e2[1], e2[2], pch = 19, col = "red")
}
png("aula13_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
