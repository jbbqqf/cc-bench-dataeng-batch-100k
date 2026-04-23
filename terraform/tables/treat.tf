# staging table for treat
# sofia: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_treat" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "treat"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["treat_id", "country"]

  schema = jsonencode([
    { name = "treat_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "treat"
    layer  = "staging"
  }
}
