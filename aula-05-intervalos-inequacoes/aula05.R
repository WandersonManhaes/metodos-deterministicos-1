# Aula 5 - Números reais: ordem, intervalos e inequações do primeiro grau

cat("--- Propriedades da ordem ---\n")
a <- -250; b <- -32
cat("a < b?", a < b, "\n")
cat("Multiplicando por 2:  2a < 2b?", 2 * a < 2 * b, "\n")
cat("Multiplicando por -2: -2a > -2b?", -2 * a > -2 * b, "(a desigualdade inverte)\n")

# Um intervalo é representado por início, fim e se cada extremo está incluído.
intervalo <- function(ini, fim, fecha_ini = FALSE, fecha_fim = FALSE)
  list(ini = ini, fim = fim, fi = fecha_ini, ff = fecha_fim)

texto <- function(I) {
  if (is.null(I)) return("vazio")
  if (I$ini == I$fim) return(paste0("{", I$ini, "}"))
  paste0(if (I$fi) "[" else "(", I$ini, ", ", I$fim, if (I$ff) "]" else ")")
}

intersecao <- function(I, J) {
  ini <- max(I$ini, J$ini); fim <- min(I$fim, J$fim)
  # O extremo só entra se pertencer aos dois intervalos.
  fi <- (I$ini < ini || I$fi) && (J$ini < ini || J$fi)
  ff <- (I$fim > fim || I$ff) && (J$fim > fim || J$ff)
  if (ini > fim || (ini == fim && !(fi && ff))) return(NULL)
  intervalo(ini, fim, fi, ff)
}

cat("\n--- Interseções ---\n")
cat("[2, 3] inter [3, 7)   =", texto(intersecao(intervalo(2, 3, TRUE, TRUE), intervalo(3, 7, TRUE))), "\n")
cat("(-1, 2) inter (0, 5)  =", texto(intersecao(intervalo(-1, 2), intervalo(0, 5))), "\n")
cat("[-6, 0) inter [-2, 5] =", texto(intersecao(intervalo(-6, 0, TRUE), intervalo(-2, 5, TRUE, TRUE))), "\n")
cat("(1, 2) inter (2, 3)   =", texto(intersecao(intervalo(1, 2), intervalo(2, 3))), "\n")

# Resolve a.x + b < 0 (ou <= 0, com inclui = TRUE)
resolver <- function(a, b, inclui = FALSE) {
  if (a == 0) stop("Com a = 0 a inequação não é do primeiro grau.")
  raiz <- -b / a
  if (a > 0) intervalo(-Inf, raiz, FALSE, inclui)   # mantém o sentido
  else       intervalo(raiz, Inf, inclui, FALSE)    # dividir por negativo inverte
}

cat("\n--- Inequações do primeiro grau ---\n")
cat("6 - 2x <= 8x  (ou -10x + 6 <= 0): S =", texto(resolver(-10, 6, TRUE)), "\n")
cat("2x < -7       (ou 2x + 7 < 0):    S =", texto(resolver(2, 7)), "\n")
cat("-13x < -5     (ou -13x + 5 < 0):  S =", texto(resolver(-13, 5)), "\n")

# Problema: um plano cobra 40 fixos + 0,50 por minuto; outro cobra 1,30 por minuto.
cat("\nO plano com taxa fixa compensa para minutos em", texto(resolver(0.5 - 1.3, 40)), "\n")

desenhar <- function() {
  L <- list(intervalo(-3, -2), intervalo(-1, 0, TRUE), intervalo(1, 2, FALSE, TRUE),
            intervalo(3, 3.5, TRUE, TRUE))
  plot(NA, xlim = c(-4, 4.5), ylim = c(-0.4, 0.6), yaxt = "n", xlab = "", ylab = "",
       main = "Bolinha cheia: incluído; vazia: excluído")
  abline(h = 0)
  for (I in L) {
    segments(I$ini, 0, I$fim, 0, lwd = 5, col = "blue")
    points(c(I$ini, I$fim), c(0, 0), pch = 21, cex = 1.6, col = "blue",
           bg = ifelse(c(I$fi, I$ff), "blue", "white"))
    text((I$ini + I$fim) / 2, 0.25, texto(I), col = "blue")
  }
}
png("aula05_R.png", width = 1000, height = 420, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
