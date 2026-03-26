# staging table for imagine
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_imagine" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "imagine"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["imagine_id", "category"]

  schema = jsonencode([
    { name = "imagine_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "imagine"
    layer  = "staging"
  }
}
