# staging table for ground
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_ground" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ground"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["ground_id", "segment"]

  schema = jsonencode([
    { name = "ground_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ground"
    layer  = "staging"
  }
}
