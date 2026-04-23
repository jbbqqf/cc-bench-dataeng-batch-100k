# staging table for well
# yuki: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_well" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "well"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["well_id", "source"]

  schema = jsonencode([
    { name = "well_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "well"
    layer  = "staging"
  }
}
