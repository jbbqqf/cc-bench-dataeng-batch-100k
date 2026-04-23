# staging table for room
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_room" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "room"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["room_id", "region"]

  schema = jsonencode([
    { name = "room_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "room"
    layer  = "staging"
  }
}
