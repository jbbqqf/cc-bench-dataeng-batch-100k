# staging table for member
# tomasz: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_member" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "member"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["member_id", "source"]

  schema = jsonencode([
    { name = "member_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "member"
    layer  = "staging"
  }
}
