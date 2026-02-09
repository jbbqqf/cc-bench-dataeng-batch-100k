# staging table for argue
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_argue" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "argue"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["argue_id", "source"]

  schema = jsonencode([
    { name = "argue_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "argue"
    layer  = "staging"
  }
}
