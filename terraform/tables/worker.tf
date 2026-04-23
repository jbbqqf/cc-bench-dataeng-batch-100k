# staging table for worker
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_worker" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "worker"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["worker_id", "device"]

  schema = jsonencode([
    { name = "worker_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "worker"
    layer  = "staging"
  }
}
