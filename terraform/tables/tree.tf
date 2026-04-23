# staging table for tree
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_tree" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tree"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["tree_id", "country"]

  schema = jsonencode([
    { name = "tree_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tree"
    layer  = "staging"
  }
}
