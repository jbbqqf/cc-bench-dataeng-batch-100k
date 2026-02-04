# staging table for act
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_act" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "act"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["act_id", "device"]

  schema = jsonencode([
    { name = "act_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "act"
    layer  = "staging"
  }
}
