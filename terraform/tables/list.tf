# staging table for list
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_list" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "list"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["list_id", "source"]

  schema = jsonencode([
    { name = "list_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "list"
    layer  = "staging"
  }
}
