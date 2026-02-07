# staging table for american
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_american" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "american"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["american_id", "device"]

  schema = jsonencode([
    { name = "american_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "american"
    layer  = "staging"
  }
}
