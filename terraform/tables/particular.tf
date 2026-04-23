# staging table for particular
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_particular" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "particular"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["particular_id", "source"]

  schema = jsonencode([
    { name = "particular_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "particular"
    layer  = "staging"
  }
}
