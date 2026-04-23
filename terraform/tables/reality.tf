# staging table for reality
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_reality" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "reality"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["reality_id", "channel"]

  schema = jsonencode([
    { name = "reality_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "reality"
    layer  = "staging"
  }
}
