# staging table for social
# yuki: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_social" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "social"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["social_id", "device"]

  schema = jsonencode([
    { name = "social_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "social"
    layer  = "staging"
  }
}
