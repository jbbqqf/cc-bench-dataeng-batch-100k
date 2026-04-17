# staging table for network
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_network" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "network"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["network_id", "channel"]

  schema = jsonencode([
    { name = "network_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "network"
    layer  = "staging"
  }
}
