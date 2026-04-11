# staging table for memory
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_memory" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "memory"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["memory_id", "channel"]

  schema = jsonencode([
    { name = "memory_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "memory"
    layer  = "staging"
  }
}
