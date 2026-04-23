# staging table for walk
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_walk" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "walk"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["walk_id", "channel"]

  schema = jsonencode([
    { name = "walk_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "walk"
    layer  = "staging"
  }
}
