# Aula 14 - Funções compostas, inversas e monótonas

compor <- function(g, f) function(x) g(f(x))      # devolve a função g o f

cat("--- Composição: (g o f)(x) = g(f(x)) ---\n")
f <- function(x) x - 2
g <- function(x) x^3
gof <- compor(g, f); fog <- compor(f, g)
x <- 0:4
print(data.frame(x, gof = gof(x), fog = fog(x)))   # a ordem importa
cat("g(f(x)) = x^3 - 6x^2 + 12x - 8?", all(gof(x) == x^3 - 6 * x^2 + 12 * x - 8), "\n")

cat("\n--- Injetora, sobrejetora, bijetora (funções finitas) ---\n")
classificar <- function(imagens, B) {
  inj <- !any(duplicated(imagens)); sob <- setequal(imagens, B)
  cat("  injetora:", inj, " sobrejetora:", sob, " tem inversa:", inj && sob, "\n")
}
cat("5->1, 6->1, 7->2 em {1, 2}:\n");       classificar(c(1, 1, 2), 1:2)
cat("5->1, 6->2, 7->3 em {1, 2, 3, 4}:\n"); classificar(1:3, 1:4)
cat("5->1, 6->2, 7->3 em {1, 2, 3}:\n");    classificar(1:3, 1:3)

cat("\n--- Função inversa: f(inversa(x)) deve devolver x ---\n")
f1 <- function(x) 3 * x + 2;             inv1 <- function(x) (x - 2) / 3
f2 <- function(x) (2 * x - 3) / (x + 4); inv2 <- function(x) (4 * x + 3) / (2 - x)
x <- c(-1, 0, 1, 5)
print(data.frame(x, inv1 = inv1(x), volta1 = f1(inv1(x)), inv2 = inv2(x), volta2 = f2(inv2(x))))

# Quando não sabemos isolar x, achamos a inversa num ponto por aproximação.
f3 <- function(x) x^2 - 6 * x + 8            # com x > 3 é crescente
cat("inversa de 3 para x^2 - 6x + 8, x > 3:",
    round(uniroot(function(x) f3(x) - 3, c(3, 10), tol = 1e-10)$root, 6), "\n")

cat("\n--- Crescimento de h em cada trecho ---\n")
h <- function(v) ifelse(v <= -2, 2, ifelse(v <= 0, -v, v^2))
for (faixa in list(c(-5, -2), c(-1.9, 0), c(0.1, 3))) {
  d <- diff(h(seq(faixa[1], faixa[2], length.out = 50)))
  tipo <- if (all(d == 0)) "constante" else if (all(d > 0)) "crescente" else "decrescente"
  cat("de", faixa[1], "a", faixa[2], ":", tipo, "\n")
}

desenhar <- function() {
  curve(x^2, 0, 3, xlim = c(0, 3), ylim = c(0, 3), asp = 1, col = "blue", lwd = 2,
        ylab = "y", main = "Gráficos simétricos em relação a y = x")
  curve(sqrt(x), 0, 3, add = TRUE, col = "orange", lwd = 2)
  abline(0, 1, lty = 2)
  legend("bottomright", c("x^2", "raiz de x", "y = x"), col = c("blue", "orange", "black"),
         lty = c(1, 1, 2), lwd = 2)
}
png("aula14_R.png", width = 700, height = 700, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
