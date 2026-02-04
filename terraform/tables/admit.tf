# staging table for admit
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_admit" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "admit"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["admit_id", "category"]

  schema = jsonencode([
    { name = "admit_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "admit"
    layer  = "staging"
  }
}
