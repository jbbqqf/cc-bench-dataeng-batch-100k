# staging table for cell
# tomasz: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_cell" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cell"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["cell_id", "source"]

  schema = jsonencode([
    { name = "cell_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cell"
    layer  = "staging"
  }
}
