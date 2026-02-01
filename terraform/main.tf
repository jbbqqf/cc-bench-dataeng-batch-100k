# Provider wiring + project-level bits shared by the rest of the config.

locals {
  # Resolve the data-lake bucket name once. Mirrors orbit.config.load_settings():
  # ORBIT_DATA_BUCKET override -> orbit-data-lake-<env>.
  data_lake_bucket = var.data_lake_bucket != "" ? var.data_lake_bucket : "orbit-data-lake-${var.env}"

  batch_sa_email = google_service_account.batch.email

  common_labels = merge(var.labels, {
    env = var.env
  })
}

provider "google" {
  project = var.project_id
  region  = var.region
}

provider "google-beta" {
  project = var.project_id
  region  = var.region
}

# APIs the batch platform needs. Composer in particular fails with a cryptic
# error if its API isn't on, so enable them explicitly rather than relying on
# whatever was clicked in the console.
resource "google_project_service" "enabled" {
  for_each = toset([
    "bigquery.googleapis.com",
    "storage.googleapis.com",
    "dataproc.googleapis.com",
    "composer.googleapis.com",
    "compute.googleapis.com",
    "iam.googleapis.com",
  ])

  project = var.project_id
  service = each.value

  # don't rip APIs out from under running jobs on a `terraform destroy`
  disable_on_destroy = false
}
