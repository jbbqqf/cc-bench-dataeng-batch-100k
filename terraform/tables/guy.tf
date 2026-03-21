# staging table for guy
# yuki: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_guy" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "guy"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["guy_id", "segment"]

  schema = jsonencode([
    { name = "guy_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "guy"
    layer  = "staging"
  }
}
