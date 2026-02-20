# staging table for chance
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_chance" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "chance"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["chance_id", "country"]

  schema = jsonencode([
    { name = "chance_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "chance"
    layer  = "staging"
  }
}
