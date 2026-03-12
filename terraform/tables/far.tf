# staging table for far
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_far" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "far"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["far_id", "category"]

  schema = jsonencode([
    { name = "far_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "far"
    layer  = "staging"
  }
}
