# staging table for reveal
# henrik: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_reveal" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "reveal"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["reveal_id", "channel"]

  schema = jsonencode([
    { name = "reveal_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "reveal"
    layer  = "staging"
  }
}
