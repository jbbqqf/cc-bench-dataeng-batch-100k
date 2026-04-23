# staging table for upon
# owolabi: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_upon" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "upon"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["upon_id", "country"]

  schema = jsonencode([
    { name = "upon_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "upon"
    layer  = "staging"
  }
}
