# staging table for behind
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_behind" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "behind"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["behind_id", "source"]

  schema = jsonencode([
    { name = "behind_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "behind"
    layer  = "staging"
  }
}
