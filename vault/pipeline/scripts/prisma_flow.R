# Draws one PRISMA 2020 flow diagram (updated-review layout) with the PRISMA2020 package (Haddaway et al., 2022; MIT licence).
#   Rscript prisma_flow.R counts.csv out_prefix "caption"
# counts.csv: columns data, n, label (from prisma_flow.py). Writes out_prefix.png, .svg and .html.
lib <- Sys.getenv("R_LIBS_USER"); .libPaths(c(lib, .libPaths()))
suppressPackageStartupMessages(library(PRISMA2020))
a <- commandArgs(trailingOnly = TRUE)
counts <- read.csv(a[1], colClasses = "character")
tpl <- read.csv(system.file("extdata", "PRISMA.csv", package = "PRISMA2020"), colClasses = "character")
for (i in seq_len(nrow(counts))) {
  k <- which(tpl$data == counts$data[i])
  tpl$n[k] <- counts$n[i]
  if (nzchar(counts$label[i])) tpl$boxtext[k] <- counts$label[i]
}
tpl$boxtext[tpl$data == "identification"] <- paste("Identification:", a[3])
d <- PRISMA_data(tpl)
p <- PRISMA_flowdiagram(d, previous = TRUE, other = TRUE, detail_databases = TRUE, fontsize = 11, interactive = FALSE)
# counts not yet known are "pending" in counts.csv; the package prints them as "n = NA", so the saved files say "pending" instead
fix <- function(f) { x <- readLines(f, warn = FALSE); writeLines(gsub("n = NA", "pending", x, fixed = TRUE), f) }
PRISMA_save(p, filename = paste0(a[2], ".svg"), filetype = "SVG", overwrite = TRUE); fix(paste0(a[2], ".svg"))
rsvg::rsvg_png(paste0(a[2], ".svg"), paste0(a[2], ".png"), width = 1800)
PRISMA_save(PRISMA_flowdiagram(d, previous = TRUE, other = TRUE, detail_databases = TRUE, fontsize = 11, interactive = TRUE),
            filename = paste0(a[2], ".html"), filetype = "HTML", overwrite = TRUE); fix(paste0(a[2], ".html"))
cat("saved", a[2], "\n")
