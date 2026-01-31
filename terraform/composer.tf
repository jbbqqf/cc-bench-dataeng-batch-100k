# Cloud Composer (managed Airflow) -- this is what schedules the daily batch,
# the sessionize Dataproc workflow, and the feature-store refresh. DAGs live in
# dags/ and are synced to the env's GCS dags folder by CI.

resource "google_composer_environment" "orbit" {
  provider = google-beta

  name    = "orbit-batch-${var.env}"
  project = var.project_id
  region  = var.region

  labels = local.common_labels

  config {
    software_config {
      image_version = var.composer_image_version

      # env vars the DAGs read. ORBIT_ENV drives orbit.config so the DAGs hit
      # the right project/dataset.
      env_variables = {
        ORBIT_ENV        = var.env
        ORBIT_GCP_PROJECT = var.project_id
        ORBIT_REGION     = var.region
      }

      # pin a couple of providers we lean on; the rest come with the image.
      pypi_packages = {
        "apache-airflow-providers-google" = ">=10.10.0"
      }

      airflow_config_overrides = {
        # our DAGs are not catchup-friendly (feature snapshot is idempotent only
        # for the latest close), so turn it off globally.
        core-dags_are_paused_at_creation = "True"
        scheduler-catchup_by_default      = "False"
      }
    }

    # Composer 2 runs on GKE Autopilot-ish workloads config. Small env -- this
    # is batch orchestration, not a high-QPS service.
    workloads_config {
      scheduler {
        cpu        = 1
        memory_gb  = 2
        storage_gb = 1
        count      = 1
      }
      web_server {
        cpu        = 1
        memory_gb  = 2
        storage_gb = 1
      }
      worker {
        cpu        = 1
        memory_gb  = 2
        storage_gb = 1
        min_count  = 1
        max_count  = 3
      }
    }

    environment_size = "ENVIRONMENT_SIZE_SMALL"

    node_config {
      service_account = local.batch_sa_email
    }
  }

  # Composer is slow to come up/tear down; don't let TF give up early.
  timeouts {
    create = "60m"
    update = "60m"
    delete = "30m"
  }
}
