# staging table for song
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_song" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "song"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["song_id", "region"]

  schema = jsonencode([
    { name = "song_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "song"
    layer  = "staging"
  }
}
