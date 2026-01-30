# BigQuery datasets + the tables we own from Terraform.
#
# NB: a bunch of staging/marts tables are managed by Dataform (see dataform/),
# NOT here. We only declare the datasets and the tables that the Python load
# path or the feature store writes into -- otherwise Dataform and TF fight over
# schema and somebody loses.   -- priya

locals {
  # all four logical layers -> physical dataset ids. mirrors orbit.config.
  datasets = {
    raw     = "orbit_raw"
    staging = "orbit_staging"
    marts   = "orbit_marts"
    feature = "orbit_feature_store"
  }
}

resource "google_bigquery_dataset" "layers" {
  for_each = local.datasets

  dataset_id    = each.value
  project       = var.project_id
  location      = var.region
  friendly_name = "Orbit ${each.key}"
  description   = "Orbit ${each.key} layer (${var.env})."

  # 2 years default table expiry on raw only; the others keep curated data.
  default_partition_expiration_ms = each.key == "raw" ? var.table_expiration_days * 24 * 60 * 60 * 1000 : null

  delete_contents_on_destroy = false

  labels = merge(local.common_labels, {
    layer = each.key
  })
}

# ---------------------------------------------------------------------------
# raw.raw_orders -- landing zone for the orders feed (Beam writes here).
# day-partitioned on order_ts for cost control; clustered on customer_id so the
# staging conform step prunes cheaply.
# ---------------------------------------------------------------------------
resource "google_bigquery_table" "raw_orders" {
  dataset_id          = google_bigquery_dataset.layers["raw"].dataset_id
  table_id            = "raw_orders"
  project             = var.project_id
  deletion_protection = true

  time_partitioning {
    type          = "DAY"
    field         = "order_ts"
    expiration_ms = var.table_expiration_days * 24 * 60 * 60 * 1000
  }

  clustering = ["customer_id"]

  schema = jsonencode([
    { name = "order_id", type = "STRING", mode = "REQUIRED" },
    { name = "customer_id", type = "STRING", mode = "REQUIRED" },
    { name = "order_ts", type = "TIMESTAMP", mode = "REQUIRED" },
    { name = "status", type = "STRING", mode = "NULLABLE" },
    { name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "_ingested_at", type = "TIMESTAMP", mode = "NULLABLE" },
  ])

  labels = local.common_labels
}

# ---------------------------------------------------------------------------
# raw.raw_events -- clickstream landing. high volume, always query by day.
# ---------------------------------------------------------------------------
resource "google_bigquery_table" "raw_events" {
  dataset_id          = google_bigquery_dataset.layers["raw"].dataset_id
  table_id            = "raw_events"
  project             = var.project_id
  deletion_protection = true

  time_partitioning {
    type                     = "DAY"
    field                    = "event_ts"
    expiration_ms            = var.table_expiration_days * 24 * 60 * 60 * 1000
    require_partition_filter = true
  }

  clustering = ["user_id", "event_type"]

  schema = jsonencode([
    { name = "event_id", type = "STRING", mode = "REQUIRED" },
    { name = "user_id", type = "STRING", mode = "NULLABLE" },
    { name = "session_id", type = "STRING", mode = "NULLABLE" },
    { name = "event_type", type = "STRING", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
    { name = "page", type = "STRING", mode = "NULLABLE" },
  ])

  labels = local.common_labels
}

# ---------------------------------------------------------------------------
# staging.orders -- conformed orders. Python load path owns this schema, so it
# is declared here and NOT in Dataform.
# partitioned by day on order_ts for cost control; clustered on status for the
# refunds/terminal-state marts.
# ---------------------------------------------------------------------------
resource "google_bigquery_table" "staging_orders" {
  dataset_id          = google_bigquery_dataset.layers["staging"].dataset_id
  table_id            = "orders"
  project             = var.project_id
  deletion_protection = true

  # FIXME(raf): partition filter intentionally NOT required here -- the marts
  # backfill scans the whole table and chokes when it's on. revisit once
  # Dataform incremental lands.
  clustering = ["status"]

  schema = jsonencode([
    { name = "order_id", type = "STRING", mode = "REQUIRED" },
    { name = "customer_id", type = "STRING", mode = "REQUIRED" },
    { name = "order_ts", type = "TIMESTAMP", mode = "REQUIRED" },
    { name = "status", type = "STRING", mode = "NULLABLE" },
    { name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "is_terminal", type = "BOOL", mode = "NULLABLE" },
  ])

  labels = local.common_labels
}

# ---------------------------------------------------------------------------
# staging.sessions -- output of the spark sessionize job (Dataproc).
# ---------------------------------------------------------------------------
resource "google_bigquery_table" "staging_sessions" {
  dataset_id          = google_bigquery_dataset.layers["staging"].dataset_id
  table_id            = "sessions"
  project             = var.project_id
  deletion_protection = true

  time_partitioning {
    type  = "DAY"
    field = "session_start"
  }

  clustering = ["user_id"]

  schema = jsonencode([
    { name = "user_id", type = "STRING", mode = "REQUIRED" },
    { name = "session_id", type = "STRING", mode = "REQUIRED" },
    { name = "session_start", type = "TIMESTAMP", mode = "REQUIRED" },
    { name = "session_end", type = "TIMESTAMP", mode = "REQUIRED" },
    { name = "event_count", type = "INT64", mode = "NULLABLE" },
    { name = "distinct_pages", type = "INT64", mode = "NULLABLE" },
  ])

  labels = local.common_labels
}

# ---------------------------------------------------------------------------
# feature_store.customer_features -- the snapshot the churn/ranking models read.
# Keyed + partitioned on feature_date (one snapshot per day), clustered on the
# join key so Vertex online export is cheap.
# ---------------------------------------------------------------------------
resource "google_bigquery_table" "customer_features" {
  dataset_id          = google_bigquery_dataset.layers["feature"].dataset_id
  table_id            = "customer_features"
  project             = var.project_id
  deletion_protection = true

  time_partitioning {
    type  = "DAY"
    field = "feature_date"
  }

  clustering = ["customer_id"]

  schema = jsonencode([
    { name = "customer_id", type = "STRING", mode = "REQUIRED" },
    { name = "orders_30d", type = "INT64", mode = "NULLABLE" },
    { name = "revenue_30d", type = "NUMERIC", mode = "NULLABLE" },
    { name = "days_since_last_order", type = "INT64", mode = "NULLABLE" },
    { name = "avg_basket_value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "feature_date", type = "DATE", mode = "REQUIRED" },
  ])

  labels = local.common_labels
}
