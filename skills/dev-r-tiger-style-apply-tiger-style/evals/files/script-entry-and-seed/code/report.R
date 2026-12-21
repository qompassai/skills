rows <- read.csv('input.csv')
sample_rows <- rows[sample(nrow(rows), 10), ]
print(nrow(sample_rows))
