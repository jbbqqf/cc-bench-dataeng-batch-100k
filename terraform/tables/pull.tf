# staging table for pull
# yuki: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_pull" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "pull"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["pull_id", "device"]

  schema = jsonencode([
    { name = "pull_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "pull"
    layer  = "staging"
  }
}
