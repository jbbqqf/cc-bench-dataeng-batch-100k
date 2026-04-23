# staging table for whether
# sofia: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_whether" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "whether"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["whether_id", "category"]

  schema = jsonencode([
    { name = "whether_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "whether"
    layer  = "staging"
  }
}
