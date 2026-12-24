# Aula 15 - As funções exponencial e logaritmo

igual <- function(a, b) isTRUE(all.equal(a, b))

cat("--- Logaritmo: log_b(x) = y  equivale a  b^y = x ---\n")
base <- c(2, 20, 15, 5, 25); x <- c(64, 1, 15, 1/25, 125)
y <- log(x) / log(base)                # mudança de base
print(data.frame(base, x, log = y, conferindo = base^y))

cat("\n--- Propriedades (com x = 8, y = 32, base 2) ---\n")
x <- 8; y <- 32
cat("log(x.y) = log x + log y?  ", igual(log2(x * y), log2(x) + log2(y)), "\n")
cat("log(x/y) = log x - log y?  ", igual(log2(x / y), log2(x) - log2(y)), "\n")
cat("log(x^5) = 5 . log x?      ", igual(log2(x^5), 5 * log2(x)), "\n")
cat("log(x + y) = log x + log y?", igual(log2(x + y), log2(x) + log2(y)), "(erro comum!)\n")

cat("\n--- Quantos dígitos tem 2^50? ---\n")
cat("50 . log 2 =", 50 * log10(2), " ->", floor(50 * log10(2)) + 1, "dígitos\n")
cat("2^50 =", format(2^50, scientific = FALSE), "\n")

cat("\n--- O número e = 1 + 1/1! + 1/2! + 1/3! + ... ---\n")
soma <- cumsum(1 / factorial(0:10))
for (n in c(1, 3, 5, 10)) cat(sprintf("até 1/%d!: %.8f\n", n, soma[n + 1]))
cat(sprintf("valor de e: %.8f\n", exp(1)))

# Aplicação: em quanto tempo um capital dobra a 1% ao mês (juros compostos)?
cat("\nA 1% ao mês, o capital dobra em", round(log(2) / log(1.01), 1), "meses\n")

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve(2^x, -3, 3, col = "blue", lwd = 2, ylab = "y", main = "Toda exponencial passa por (0, 1)")
  curve(0.5^x, add = TRUE, col = "orange", lwd = 2)
  points(0, 1, pch = 19, col = "red")
  legend("top", c("2^x", "(1/2)^x"), col = c("blue", "orange"), lwd = 2)
  curve(2^x, -3, 3, xlim = c(-3, 8), ylim = c(-3, 8), asp = 1, col = "blue", lwd = 2, ylab = "y",
        main = "Inversas: simetria em y = x")
  curve(log2(x), 0.1, 8, add = TRUE, col = "darkgreen", lwd = 2)
  abline(0, 1, lty = 2); abline(h = 0, v = 0, col = "gray")
  legend("bottomright", c("2^x", "log2(x)"), col = c("blue", "darkgreen"), lwd = 2)
}
png("aula15_R.png", width = 1200, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
