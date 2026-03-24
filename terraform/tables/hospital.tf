# staging table for hospital
# dana: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_hospital" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hospital"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["hospital_id", "channel"]

  schema = jsonencode([
    { name = "hospital_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hospital"
    layer  = "staging"
  }
}
