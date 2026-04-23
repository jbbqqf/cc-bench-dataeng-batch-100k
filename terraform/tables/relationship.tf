# staging table for relationship
# dana: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_relationship" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "relationship"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["relationship_id", "country"]

  schema = jsonencode([
    { name = "relationship_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "relationship"
    layer  = "staging"
  }
}
