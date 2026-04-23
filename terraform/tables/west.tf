# staging table for west
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_west" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "west"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["west_id", "device"]

  schema = jsonencode([
    { name = "west_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "west"
    layer  = "staging"
  }
}
