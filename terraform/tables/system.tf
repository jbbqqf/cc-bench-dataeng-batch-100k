# staging table for system
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_system" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "system"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["system_id", "category"]

  schema = jsonencode([
    { name = "system_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "system"
    layer  = "staging"
  }
}
