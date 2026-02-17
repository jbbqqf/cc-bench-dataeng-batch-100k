# staging table for card
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_card" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "card"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["card_id", "channel"]

  schema = jsonencode([
    { name = "card_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "card"
    layer  = "staging"
  }
}
