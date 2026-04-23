# staging table for taxes
# henrik: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_taxes" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "taxes"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["taxes_id", "category"]

  schema = jsonencode([
    { name = "taxes_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "taxes"
    layer  = "staging"
  }
}
