# staging table for talk
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_talk" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "talk"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["talk_id", "source"]

  schema = jsonencode([
    { name = "talk_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "talk"
    layer  = "staging"
  }
}
