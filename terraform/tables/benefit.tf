# staging table for benefit
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_benefit" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "benefit"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["benefit_id", "region"]

  schema = jsonencode([
    { name = "benefit_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "benefit"
    layer  = "staging"
  }
}
