# staging table for join
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_join" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "join"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["join_id", "region"]

  schema = jsonencode([
    { name = "join_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "join"
    layer  = "staging"
  }
}
