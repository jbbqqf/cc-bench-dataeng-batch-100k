# staging table for fish
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_fish" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fish"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["fish_id", "region"]

  schema = jsonencode([
    { name = "fish_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fish"
    layer  = "staging"
  }
}
