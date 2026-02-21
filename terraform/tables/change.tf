# staging table for change
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_change" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "change"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["change_id", "region"]

  schema = jsonencode([
    { name = "change_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "change"
    layer  = "staging"
  }
}
