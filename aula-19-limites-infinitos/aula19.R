# Aula 19 - Limites infinitos e assíntotas verticais

cat("--- 1/x quando x tende a 0 pela direita ---\n")
x <- c(1, 0.5, 0.01, 0.0001)
print(data.frame(x, um_sobre_x = 1 / x))

cat("\n--- Cuidado: uma tabela curta pode enganar ---\n")
g <- function(x) (1 - 2000 * x) / (1000 * x^2)
x <- c(0.1, 0.01, 0.001, 0.0005, 0.0002, 0.0001)
print(data.frame(x, g = g(x)))
cat("Até 0,001 parecia ir para -Inf, mas o numerador tende a 1 > 0: o limite é +Inf.\n")
h <- function(x) (1000 + x) / (8 * x^2 + 0.01)
cat("Já (1000 + x)/(8x^2 + 0,01) tem limite finito:", format(h(0), scientific = FALSE), "\n")

# Num zero do denominador (com numerador não nulo), basta estudar o sinal de cada lado.
comportamento <- function(f, p, passo = 1e-6) {
  sinal <- function(v) if (v > 0) "+Inf" else "-Inf"
  cat("  x =", p, ": pela esquerda", sinal(f(p - passo)), ", pela direita", sinal(f(p + passo)), "\n")
}

cat("\n--- Assíntotas verticais ---\n")
f1 <- function(x) (2 * x - 3) / (x^2 - x - 6)
cat("(2x - 3)/(x^2 - x - 6): denominador zero em", sort(round(Re(polyroot(c(-6, -1, 1))), 6)), "\n")
comportamento(f1, -2); comportamento(f1, 3)
f2 <- function(x) x / ((x - 1)^2 * (x + 2))
cat("x/((x - 1)^2 (x + 2)): denominador zero em -2 e 1\n")
comportamento(f2, -2); comportamento(f2, 1)
cat("(x^2 - 1)/(x + 1): em x = -1 o numerador também se anula.\n")
f3 <- function(x) (x^2 - 1) / (x + 1)
cat("  f(-1,000001) =", f3(-1.000001), " f(-0,999999) =", f3(-0.999999), "-> só um furo, sem assíntota\n")

# Desenha cada ramo separado, para não ligar os lados da assíntota.
ramos <- function(f, polos, xmin, xmax, ymax, titulo) {
  plot(NA, xlim = c(xmin, xmax), ylim = c(-ymax, ymax), xlab = "x", ylab = "y", main = titulo)
  lim <- c(xmin, polos, xmax)
  for (i in seq_len(length(lim) - 1)) {
    t <- seq(lim[i] + 1e-3, lim[i + 1] - 1e-3, length.out = 600)
    lines(t, f(t), col = "blue", lwd = 2)
  }
  abline(v = polos, col = "red", lty = 2); abline(h = 0)
}
desenhar <- function() {
  par(mfrow = c(1, 2))
  ramos(f1, c(-2, 3), -7, 8, 6, "(2x - 3)/(x^2 - x - 6)")
  ramos(f2, c(-2, 1), -5, 4, 6, "x/((x - 1)^2 (x + 2))")
}
png("aula19_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
