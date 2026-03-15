# staging table for focus
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_focus" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "focus"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["focus_id", "source"]

  schema = jsonencode([
    { name = "focus_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "focus"
    layer  = "staging"
  }
}
