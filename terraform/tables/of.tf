# staging table for of
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_of" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "of"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["of_id", "region"]

  schema = jsonencode([
    { name = "of_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "of"
    layer  = "staging"
  }
}
