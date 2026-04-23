# staging table for professional
# marcus: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_professional" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "professional"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["professional_id", "country"]

  schema = jsonencode([
    { name = "professional_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "professional"
    layer  = "staging"
  }
}
