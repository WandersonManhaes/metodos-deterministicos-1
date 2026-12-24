# Aula 1 - Conjuntos: pertinência, operações e número de elementos
# Em R, usamos vetores sem repetição para representar conjuntos.

A <- c("a", "b", "c", "d", "e")
B <- c("a", "e", "i")
C <- c("f", "g")

mostrar <- function(nome, x) cat(nome, "= {", paste(sort(x), collapse = ", "), "}\n")

cat("--- Pertinência e inclusão ---\n")
cat("a pertence a A?", "a" %in% A, "\n")
cat("i pertence a A?", "i" %in% A, "\n")
cat("{a, e} está contido em A?", all(c("a", "e") %in% A), "\n")
cat("B está contido em A?", all(B %in% A), "\n")

cat("\n--- Operações ---\n")
mostrar("A união B", union(A, B))
mostrar("A interseção B", intersect(A, B))
mostrar("A - B", setdiff(A, B))
mostrar("B - A", setdiff(B, A))
cat("B x C:\n")
print(expand.grid(b = B, c = C))

cat("\n--- Complementar em relação a um universo U ---\n")
U <- letters[1:9]
mostrar("Complementar de A", setdiff(U, A))

cat("\n--- Número de elementos ---\n")
cat("n(A) + n(B) - n(A inter B) =", length(A) + length(B) - length(intersect(A, B)), "\n")
cat("n(A união B)               =", length(union(A, B)), "\n")
cat("n(B x C) = n(B) . n(C)     =", nrow(expand.grid(B, C)), "=", length(B) * length(C), "\n")

# Problema: numa turma de 40 alunos, 25 leem o jornal X, 18 leem o Y e 9 leem os dois.
ao_menos_um <- 25 + 18 - 9
cat("\nLeem ao menos um jornal:", ao_menos_um, "\n")
cat("Não leem nenhum:", 40 - ao_menos_um, "\n")

# Diagrama de Venn de A e B
desenhar <- function() {
  plot(NA, xlim = c(-3.2, 3.2), ylim = c(-2, 2.2), asp = 1, axes = FALSE,
       xlab = "", ylab = "", main = "Diagrama de Venn de A e B")
  symbols(c(-1, 1), c(0, 0), circles = c(1.7, 1.7), inches = FALSE, add = TRUE,
          bg = c(rgb(0, 0.4, 0.8, 0.35), rgb(1, 0.5, 0, 0.35)))
  text(-1.7, 0, paste(sort(setdiff(A, B)), collapse = "\n"), cex = 1.3)
  text(0, 0, paste(sort(intersect(A, B)), collapse = "\n"), cex = 1.3)
  text(1.7, 0, paste(sort(setdiff(B, A)), collapse = "\n"), cex = 1.3)
  text(c(-2.4, 2.4), c(1.7, 1.7), c("A", "B"), cex = 1.5)
}
png("aula01_R.png", width = 900, height = 600, res = 120); desenhar(); invisible(dev.off())
if (interactive()) desenhar()
