# Aula 2 - Números naturais, inteiros e racionais

cat("--- Inteiros: sinais e ordem das operações ---\n")
cat("-6 + (-43) =", -6 + (-43), "\n")
cat("-63 + 43   =", -63 + 43, "\n")
cat("(-63) . 43 =", (-63) * 43, "\n")
cat("9 - 2 . 3 . 9 - 2 . 3     =", 9 - 2 * 3 * 9 - 2 * 3, "\n")
cat("(9 - 2 . 3) . (9 - 2 . 3) =", (9 - 2 * 3) * (9 - 2 * 3), "\n")

# O R não tem um tipo "fração". Construímos um: c(numerador, denominador).
mdc <- function(a, b) if (b == 0) abs(a) else mdc(b, a %% b)
fracao <- function(m, n) {
  if (n == 0) stop("O denominador não pode ser zero.")
  s <- sign(n)                      # deixa o denominador positivo
  d <- mdc(abs(m), abs(n))
  c(s * m / d, s * n / d)
}
soma    <- function(x, y) fracao(x[1] * y[2] + y[1] * x[2], x[2] * y[2])
produto <- function(x, y) fracao(x[1] * y[1], x[2] * y[2])
divide  <- function(x, y) fracao(x[1] * y[2], x[2] * y[1])
texto   <- function(x) if (x[2] == 1) paste(x[1]) else paste0(x[1], "/", x[2])

cat("\n--- Racionais ---\n")
cat("3/9 simplificada =", texto(fracao(3, 9)), "\n")
cat("-2/3 + 8/5   =", texto(soma(fracao(-2, 3), fracao(8, 5))), "\n")
cat("5/7 . (-2/3) =", texto(produto(fracao(5, 7), fracao(-2, 3))), "\n")
cat("2/3 : 1/5    =", texto(divide(fracao(2, 3), fracao(1, 5))), "\n")

# m/n = p/q se, e somente se, m.q = p.n
equivalentes <- function(m, n, p, q) m * q == p * n
cat("\n2/3 = 7/11?", equivalentes(2, 3, 7, 11), "\n")
cat("5/(-3) = -10/6?", equivalentes(5, -3, -10, 6), "\n")

cat("\n--- Localização na reta ---\n")
for (r in list(c(153, 4), c(-127, 5), c(73, 4))) {
  k <- r[1] %/% r[2]                # quociente inteiro (arredonda para baixo)
  f <- fracao(r[1] %% r[2], r[2])
  cat(texto(r), "=", k, "+", texto(f), " -> fica entre", k, "e", k + 1, "\n")
}

cat("\n--- Ordem ---\n")
numeros <- list(fracao(3, 6), fracao(-12, 5), fracao(9, 13), fracao(19, -5))
valores <- sapply(numeros, function(x) x[1] / x[2])
rotulos <- sapply(numeros, texto)
cat("Ordem crescente:", paste(rotulos[order(valores)], collapse = " < "), "\n")

# Problema: num grupo, 1/6 são ingleses, 1/2 são franceses e os 10 restantes, americanos.
resto <- soma(fracao(1, 1), produto(fracao(-1, 1), soma(fracao(1, 6), fracao(1, 2))))
cat("\nFração de americanos:", texto(resto), "-> total de turistas:",
    texto(divide(fracao(10, 1), resto)), "\n")

desenhar <- function() {
  plot(NA, xlim = c(-5.3, 2.3), ylim = c(-0.6, 0.6), axes = FALSE, xlab = "", ylab = "",
       main = "Números racionais na reta")
  abline(h = 0)
  segments(-5:2, -0.05, -5:2, 0.05); text(-5:2, -0.2, -5:2)
  points(valores, rep(0, 4), pch = 19, col = "red")
  text(sort(valores), c(0.15, 0.32), rotulos[order(valores)], col = "red")   # alturas alternadas
}
png("aula02_R.png", width = 1000, height = 420, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
