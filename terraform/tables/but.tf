# staging table for but
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_but" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "but"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["but_id", "category"]

  schema = jsonencode([
    { name = "but_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "but"
    layer  = "staging"
  }
}
