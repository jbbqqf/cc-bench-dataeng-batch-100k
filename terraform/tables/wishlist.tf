# staging table for wishlist
# yuki: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_wishlist" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "wishlist"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["wishlist_id", "channel"]

  schema = jsonencode([
    { name = "wishlist_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "wishlist"
    layer  = "staging"
  }
}
