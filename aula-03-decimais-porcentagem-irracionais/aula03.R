# Aula 3 - Representação decimal, porcentagem e números irracionais

# Divide m por n como no algoritmo da chave e põe o período entre parênteses.
decimal_com_periodo <- function(m, n) {
  sinal <- if (m * n < 0) "-" else ""
  m <- abs(m); n <- abs(n)
  inteiro <- m %/% n; resto <- m %% n
  digitos <- c(); vistos <- c()
  while (resto != 0 && !(resto %in% vistos)) {   # resto repetido = começo do período
    vistos <- c(vistos, resto)
    digitos <- c(digitos, (resto * 10) %/% n)
    resto <- (resto * 10) %% n
  }
  if (length(digitos) == 0) return(paste0(sinal, inteiro))
  if (resto != 0) {
    i <- match(resto, vistos)
    digitos[i] <- paste0("(", digitos[i])
    digitos <- c(digitos, ")")
  }
  paste0(sinal, inteiro, ",", paste(digitos, collapse = ""))
}

cat("--- Da fração para o decimal (período entre parênteses) ---\n")
for (f in list(c(312, 25), c(267, 1000), c(1, 3), c(8, 33), c(-135, 21), c(29, 17)))
  cat(f[1], "/", f[2], "=", decimal_com_periodo(f[1], f[2]), "\n")

cat("\n--- Porcentagem ---\n")
cat("32% de 250 =", 0.32 * 250, "\n")
cat("30 corresponde a 20% de", 30 / 0.20, "\n")
cat("De 15 para 21 toneladas: aumento de", 100 * (21 - 15) / 15, "%\n")

# Variações percentuais sucessivas: multiplicamos os fatores (1 + p/100)
aplicar_taxas <- function(valor, taxas) valor * prod(1 + taxas / 100)

cat("\n--- Variações sucessivas ---\n")
cat("2000 com +10%, +20% e +30%:", aplicar_taxas(2000, c(10, 20, 30)), "\n")
cat("2000 com -10%, -20% e -30%:", aplicar_taxas(2000, c(-10, -20, -30)), "\n")
cat("100 com +20% e depois -20%:", aplicar_taxas(100, c(20, -20)), " (não volta a 100)\n")

# Salário: fixo de 2300 + 3% do que exceder 10000 em vendas, com 10% de descontos.
bruto <- 4500 / 0.90
vendas <- (bruto - 2300) / 0.03 + 10000
cat("Para receber 4500 líquidos: bruto =", bruto, "e vendas =", format(vendas, scientific = FALSE), "\n")

cat("\n--- Raiz de 2: aproximação por bisseção ---\n")
a <- 1; b <- 2                        # 1^2 < 2 < 2^2
for (i in 1:20) {
  meio <- (a + b) / 2
  if (meio^2 < 2) a <- meio else b <- meio
}
cat(sprintf("%.6f < raiz de 2 < %.6f   (sqrt(2) = %.6f)\n", a, b, sqrt(2)))

cat("\n--- Pi: polígonos inscritos num círculo de diâmetro 1 (Arquimedes) ---\n")
ns <- 6 * 2^(0:4); perimetros <- numeric(5); lado <- 0.5
for (i in seq_along(ns)) {
  perimetros[i] <- ns[i] * lado
  cat(sprintf("%3d lados: perímetro = %.5f\n", ns[i], perimetros[i]))
  lado <- sqrt((1 - sqrt(1 - lado^2)) / 2)   # lado do polígono com o dobro de lados
}

desenhar <- function() {
  plot(ns, perimetros, type = "b", pch = 19, col = "blue", ylim = c(3, 3.16),
       xlab = "número de lados", ylab = "perímetro",
       main = "Polígonos inscritos se aproximam de pi")
  abline(h = pi, col = "red", lty = 2)
  legend("bottomright", c("perímetro", "pi"), col = c("blue", "red"), lty = 1:2)
}
png("aula03_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
