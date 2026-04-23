# staging table for word
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_word" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "word"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["word_id", "region"]

  schema = jsonencode([
    { name = "word_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "word"
    layer  = "staging"
  }
}
