# staging table for family
# sofia: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_family" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "family"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["family_id", "country"]

  schema = jsonencode([
    { name = "family_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "family"
    layer  = "staging"
  }
}
