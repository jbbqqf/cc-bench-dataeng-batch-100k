# staging table for morning
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_morning" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "morning"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["morning_id", "device"]

  schema = jsonencode([
    { name = "morning_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "morning"
    layer  = "staging"
  }
}
