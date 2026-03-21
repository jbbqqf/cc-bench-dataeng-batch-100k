# staging table for gun
# dana: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_gun" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "gun"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["gun_id", "source"]

  schema = jsonencode([
    { name = "gun_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "gun"
    layer  = "staging"
  }
}
