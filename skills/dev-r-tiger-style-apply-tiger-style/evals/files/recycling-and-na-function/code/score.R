score <- function(scores, weights) {
  total <- scores + weights
  mean(total)
}
