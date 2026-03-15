# staging table for food
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_food" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "food"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["food_id", "region"]

  schema = jsonencode([
    { name = "food_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "food"
    layer  = "staging"
  }
}
