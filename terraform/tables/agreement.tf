# staging table for agreement
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_agreement" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "agreement"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["agreement_id", "device"]

  schema = jsonencode([
    { name = "agreement_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "agreement"
    layer  = "staging"
  }
}
