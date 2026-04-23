# staging table for when
# owolabi: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_when" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "when"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["when_id", "source"]

  schema = jsonencode([
    { name = "when_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "when"
    layer  = "staging"
  }
}
