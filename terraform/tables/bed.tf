# staging table for bed
# sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_bed" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "bed"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["bed_id", "device"]

  schema = jsonencode([
    { name = "bed_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "bed"
    layer  = "staging"
  }
}
