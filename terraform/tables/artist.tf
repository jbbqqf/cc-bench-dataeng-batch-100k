# staging table for artist
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_artist" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "artist"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["artist_id", "channel"]

  schema = jsonencode([
    { name = "artist_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "artist"
    layer  = "staging"
  }
}
