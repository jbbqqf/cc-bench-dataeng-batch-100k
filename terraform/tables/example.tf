# staging table for example
# owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_example" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "example"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["example_id", "device"]

  schema = jsonencode([
    { name = "example_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "example"
    layer  = "staging"
  }
}
