# staging table for shoulder
# yuki: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_shoulder" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "shoulder"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["shoulder_id", "source"]

  schema = jsonencode([
    { name = "shoulder_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "shoulder"
    layer  = "staging"
  }
}
