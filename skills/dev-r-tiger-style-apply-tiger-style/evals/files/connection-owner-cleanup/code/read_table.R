read_scores <- function(con_path, table) {
  con <- dbConnect(RSQLite::SQLite(), con_path)
  out <- dbReadTable(con, table)
  dbDisconnect(con)
  out
}
