# staging table for radio
# marcus: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_radio" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "radio"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["radio_id", "region"]

  schema = jsonencode([
    { name = "radio_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "radio"
    layer  = "staging"
  }
}
