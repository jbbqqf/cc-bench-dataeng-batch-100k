# staging table for scientist
# henrik: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_scientist" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "scientist"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["scientist_id", "region"]

  schema = jsonencode([
    { name = "scientist_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "scientist"
    layer  = "staging"
  }
}
