# staging table for across
# sofia: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_across" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "across"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["across_id", "device"]

  schema = jsonencode([
    { name = "across_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "across"
    layer  = "staging"
  }
}
