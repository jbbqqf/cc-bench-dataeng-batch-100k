# staging table for make
# owolabi: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_make" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "make"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["make_id", "channel"]

  schema = jsonencode([
    { name = "make_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "make"
    layer  = "staging"
  }
}
