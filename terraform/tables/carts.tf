# staging table for carts
# sofia: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_carts" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "carts"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["carts_id", "segment"]

  schema = jsonencode([
    { name = "carts_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "carts"
    layer  = "staging"
  }
}
