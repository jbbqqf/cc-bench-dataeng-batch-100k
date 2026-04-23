# staging table for training
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_training" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "training"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["training_id", "channel"]

  schema = jsonencode([
    { name = "training_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "training"
    layer  = "staging"
  }
}
