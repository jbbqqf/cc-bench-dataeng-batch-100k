# staging table for machine
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_machine" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "machine"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["machine_id", "channel"]

  schema = jsonencode([
    { name = "machine_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "machine"
    layer  = "staging"
  }
}
