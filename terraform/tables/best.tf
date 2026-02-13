# staging table for best
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_best" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "best"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["best_id", "region"]

  schema = jsonencode([
    { name = "best_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "best"
    layer  = "staging"
  }
}
