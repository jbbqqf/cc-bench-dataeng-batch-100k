# staging table for grow
# owolabi: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_grow" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "grow"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["grow_id", "country"]

  schema = jsonencode([
    { name = "grow_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "grow"
    layer  = "staging"
  }
}
