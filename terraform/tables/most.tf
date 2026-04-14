# staging table for most
# owolabi: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_most" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "most"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["most_id", "device"]

  schema = jsonencode([
    { name = "most_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "most"
    layer  = "staging"
  }
}
