# staging table for someone
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_someone" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "someone"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["someone_id", "device"]

  schema = jsonencode([
    { name = "someone_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "someone"
    layer  = "staging"
  }
}
