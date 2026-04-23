# staging table for though
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_though" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "though"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["though_id", "source"]

  schema = jsonencode([
    { name = "though_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "though"
    layer  = "staging"
  }
}
