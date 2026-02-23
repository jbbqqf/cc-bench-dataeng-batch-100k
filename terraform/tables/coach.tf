# staging table for coach
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_coach" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "coach"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["coach_id", "category"]

  schema = jsonencode([
    { name = "coach_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "coach"
    layer  = "staging"
  }
}
