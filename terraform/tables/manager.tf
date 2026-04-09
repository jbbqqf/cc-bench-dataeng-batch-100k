# staging table for manager
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_manager" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "manager"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["manager_id", "segment"]

  schema = jsonencode([
    { name = "manager_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "manager"
    layer  = "staging"
  }
}
