# staging table for congress
# dana: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_congress" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "congress"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["congress_id", "region"]

  schema = jsonencode([
    { name = "congress_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "congress"
    layer  = "staging"
  }
}
