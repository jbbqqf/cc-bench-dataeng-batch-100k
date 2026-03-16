# staging table for former
# sofia: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_former" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "former"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["former_id", "category"]

  schema = jsonencode([
    { name = "former_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "former"
    layer  = "staging"
  }
}
