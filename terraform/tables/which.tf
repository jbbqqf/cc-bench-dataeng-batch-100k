# staging table for which
# tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_which" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "which"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["which_id", "channel"]

  schema = jsonencode([
    { name = "which_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "which"
    layer  = "staging"
  }
}
