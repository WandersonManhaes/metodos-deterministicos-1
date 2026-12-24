# Aula 16 - A ideia de limite: aproximações, velocidade instantânea e translações
# O R básico não calcula limites de forma simbólica. Observamos os valores da
# função em pontos cada vez mais próximos.

passos <- 10^-(1:5)

cat("--- Aproximar-se de um ponto: x^2 + 1 quando x tende a 2 ---\n")
f <- function(x) x^2 + 1
print(data.frame(passo = passos, pela_esquerda = f(2 - passos), pela_direita = f(2 + passos)), digits = 8)

cat("\n--- Velocidade instantânea como limite das velocidades médias ---\n")
s <- function(t) t^2 + 3 * t + 10                  # posição (cm) no instante t (s)
v_media <- function(t) (s(t) - s(1)) / (t - 1)
cat("v_media(1) =", v_media(1), "(0/0: não existe)\n")
print(data.frame(t = 1 + passos, v_media = v_media(1 + passos)), digits = 8)
cat("Fatorando: (t - 1)(t + 4)/(t - 1) = t + 4, que tende a 5 cm/s\n")

cat("\n--- Custo marginal ---\n")
custo <- function(x) 300 + 0.0005 * x^2 - 0.02 * x   # custo de x sabonetes
cat("c(1000) =", custo(1000), "\n")
cat("Custo de passar de 1000 para 1001 unidades:", custo(1001) - custo(1000), "\n")
taxa <- function(x) (custo(x) - custo(1000)) / (x - 1000)
print(data.frame(x = 1000 + passos, taxa = taxa(1000 + passos)), digits = 8)

cat("\n--- Um limite que exige fatoração: (x^3 - 8)/(x^2 - 4) em x = 2 ---\n")
g <- function(x) (x^3 - 8) / (x^2 - 4)
print(data.frame(passo = passos, pela_esquerda = g(2 - passos), pela_direita = g(2 + passos)), digits = 8)
cat("Os valores se aproximam de 3\n")

desenhar <- function() {
  par(mfrow = c(1, 2))
  curve(s, 0, 3, lwd = 2, col = "blue", xlab = "t (s)", ylab = "s (cm)", main = "Secantes e tangente")
  for (t1 in c(2.5, 1.7)) abline(s(1) - v_media(t1), v_media(t1), lty = 2, col = "darkgreen")
  abline(s(1) - 5, 5, col = "red"); points(1, s(1), pch = 19)
  plot(NA, xlim = c(-5, 4), ylim = c(-6, 8), xlab = "x", ylab = "y", main = "1/x e 1/(x + 1) + 2")
  curve(1 / x, -5, -0.05, add = TRUE, lty = 3); curve(1 / x, 0.05, 4, add = TRUE, lty = 3)
  curve(1 / (x + 1) + 2, -5, -1.05, add = TRUE, col = "blue", lwd = 2)
  curve(1 / (x + 1) + 2, -0.95, 4, add = TRUE, col = "blue", lwd = 2)
  abline(v = -1, h = 2, lty = 2, col = "red")
}
png("aula16_R.png", width = 1200, height = 550, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
