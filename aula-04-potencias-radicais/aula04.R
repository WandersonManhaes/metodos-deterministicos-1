# Aula 4 - Potências, radicais e expressões numéricas

igual <- function(x, y) isTRUE(all.equal(x, y))   # compara decimais com tolerância

cat("--- Potências ---\n")
cat("5^3 =", 5^3, "  25^2 =", 25^2, "  5^(-2) =", 5^(-2), "\n")
cat("3^2 . 3^5 = 3^7?", 3^2 * 3^5 == 3^7, "\n")
cat("(2^3)^5 = 2^15?", (2^3)^5 == 2^15, "\n")
# Cuidado: o expoente é calculado antes do sinal de menos.
cat("-3^2 =", -3^2, "  mas (-3)^2 =", (-3)^2, "\n")

cat("\n--- Raízes ---\n")
# Em R, (-8)^(1/3) dá NaN. Para índice ímpar, tratamos o sinal à parte.
raiz <- function(b, n) {
  if (b < 0 && n %% 2 == 0) stop("Índice par de número negativo não é real.")
  sign(b) * abs(b)^(1 / n)
}
cat("(-8)^(1/3) em R =", (-8)^(1/3), "\n")
cat("Raiz real correta =", raiz(-8, 3), "\n")
cat("Raiz quinta de -32 =", raiz(-32, 5), "\n")
cat("Raiz cúbica de -250 = -5 . raiz cúbica de 2?", igual(raiz(-250, 3), -5 * raiz(2, 3)), "\n")
cat("(-8)^(5/3) =", raiz(-8, 3)^5, "\n")

cat("\n--- Expressões numéricas (ordem: potências, produtos, somas) ---\n")
cat("1^4 - (-2)^4 - (-2)^3 + 0^7 + 32^0 + 8 . 2^2 =",
    1^4 - (-2)^4 - (-2)^3 + 0^7 + 32^0 + 8 * 2^2, "\n")
cat("-(-3)^3 - (2^2)^3 =", -(-3)^3 - (2^2)^3, "\n")

cat("\n--- Produtos notáveis (teste com números sorteados) ---\n")
set.seed(1)
a <- runif(1, 1, 10); b <- runif(1, 1, 10)
cat("(a + b)^2 = a^2 + 2ab + b^2?", igual((a + b)^2, a^2 + 2 * a * b + b^2), "\n")
cat("(a - b)^2 = a^2 - 2ab + b^2?", igual((a - b)^2, a^2 - 2 * a * b + b^2), "\n")
cat("(a + b)(a - b) = a^2 - b^2?", igual((a + b) * (a - b), a^2 - b^2), "\n")

cat("\n--- Racionalização: as duas formas têm o mesmo valor ---\n")
cat("(1 - V5)/V5  =", (1 - sqrt(5)) / sqrt(5), " e V5/5 - 1     =", sqrt(5) / 5 - 1, "\n")
cat("V6/(V2 - V3) =", sqrt(6) / (sqrt(2) - sqrt(3)), "e -2V3 - 3V2   =",
    -2 * sqrt(3) - 3 * sqrt(2), "\n")

cat("\n--- Equações com expoentes ---\n")
cat("5^(3x-2) = 1 exige 3x - 2 = 0, logo x =", 2 / 3, "\n")
cat("16^(x+2) = 2^(3x-1) exige 4(x+2) = 3x - 1, logo x =", -9, "\n")
cat("Conferindo a segunda:", igual(16^(-9 + 2), 2^(3 * (-9) - 1)), "\n")

desenhar <- function() {
  t <- seq(-2, 2, length.out = 401)
  plot(NA, xlim = c(-2, 2), ylim = c(-6, 6), xlab = "x", ylab = "",
       main = "Potências pares e ímpares")
  abline(h = 0, v = 0)
  for (n in 2:5) lines(t, t^n, col = n, lwd = 2)
  legend("bottomright", paste0("x^", 2:5), col = 2:5, lwd = 2)
}
png("aula04_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
