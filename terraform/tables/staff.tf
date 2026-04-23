# staging table for staff
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_staff" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "staff"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["staff_id", "region"]

  schema = jsonencode([
    { name = "staff_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "staff"
    layer  = "staging"
  }
}
