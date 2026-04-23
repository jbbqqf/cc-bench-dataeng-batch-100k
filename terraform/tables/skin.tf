# staging table for skin
# yuki: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_skin" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "skin"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["skin_id", "source"]

  schema = jsonencode([
    { name = "skin_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "skin"
    layer  = "staging"
  }
}
