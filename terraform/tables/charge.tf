# staging table for charge
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_charge" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "charge"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["charge_id", "category"]

  schema = jsonencode([
    { name = "charge_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "charge"
    layer  = "staging"
  }
}
