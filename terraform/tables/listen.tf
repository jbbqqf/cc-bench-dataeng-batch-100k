# staging table for listen
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_listen" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "listen"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["listen_id", "segment"]

  schema = jsonencode([
    { name = "listen_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "listen"
    layer  = "staging"
  }
}
