# staging table for stay
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_stay" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "stay"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["stay_id", "country"]

  schema = jsonencode([
    { name = "stay_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "stay"
    layer  = "staging"
  }
}
