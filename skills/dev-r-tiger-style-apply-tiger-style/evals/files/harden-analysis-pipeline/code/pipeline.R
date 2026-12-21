summarise_groups <- function(df) {
  out <- sapply(split(df$value, df$group), mean)
  out[1:length(out)]
}
