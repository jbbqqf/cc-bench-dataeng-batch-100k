# staging table for bar
# tomasz: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_bar" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "bar"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["bar_id", "region"]

  schema = jsonencode([
    { name = "bar_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "bar"
    layer  = "staging"
  }
}
