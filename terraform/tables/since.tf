# staging table for since
# dana: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_since" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "since"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["since_id", "category"]

  schema = jsonencode([
    { name = "since_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "since"
    layer  = "staging"
  }
}
