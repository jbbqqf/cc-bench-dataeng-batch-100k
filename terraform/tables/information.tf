# staging table for information
# owolabi: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_information" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "information"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["information_id", "device"]

  schema = jsonencode([
    { name = "information_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "information"
    layer  = "staging"
  }
}
