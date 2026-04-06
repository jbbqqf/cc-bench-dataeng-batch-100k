# staging table for loss
# dana: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_loss" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "loss"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["loss_id", "region"]

  schema = jsonencode([
    { name = "loss_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "loss"
    layer  = "staging"
  }
}
