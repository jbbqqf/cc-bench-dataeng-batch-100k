# Dataproc for the PySpark sessionize job (orbit.spark.sessionize). We run it as
# a managed-cluster workflow template so the cluster only exists for the life of
# the job -- cheaper than a long-lived cluster for a once-a-day batch.

resource "google_dataproc_workflow_template" "sessionize" {
  name     = "orbit-sessionize-${var.env}"
  project  = var.project_id
  location = var.region

  labels = local.common_labels

  placement {
    managed_cluster {
      cluster_name = "orbit-sessionize"

      config {
        gce_cluster_config {
          zone            = "${var.region}-b"
          service_account = local.batch_sa_email
          # internal-IP only; the cluster talks to BQ + GCS over the Google
          # backbone, no public ingress needed.
          internal_ip_only = true

          service_account_scopes = [
            "https://www.googleapis.com/auth/cloud-platform",
          ]
        }

        master_config {
          num_instances = 1
          machine_type  = var.dataproc_machine_type
          disk_config {
            boot_disk_size_gb = 100
            boot_disk_type    = "pd-standard"
          }
        }

        worker_config {
          num_instances = var.dataproc_worker_count
          machine_type  = var.dataproc_machine_type
          disk_config {
            boot_disk_size_gb = 200
            boot_disk_type    = "pd-ssd"
          }
        }

        software_config {
          image_version = "2.1-debian11"
          # keep ephemeral clusters from idling on our dime if the job hangs
          properties = {
            "dataproc:dataproc.allow.zero.workers" = "false"
          }
        }

        # auto-delete the cluster ~2h after the job, belt-and-braces in case the
        # workflow's own teardown is skipped on failure.
        lifecycle_config {
          auto_delete_ttl = "7200s"
        }
      }
    }
  }

  jobs {
    step_id = "sessionize"
    pyspark_job {
      # the entrypoint is packaged into the spark image; this path is the copy
      # uploaded to the lake by CI on each release.
      main_python_file_uri = "gs://${local.data_lake_bucket}/spark-staging/sessionize_main.py"

      python_file_uris = [
        "gs://${local.data_lake_bucket}/spark-staging/orbit_spark.zip",
      ]

      # --date is templated at trigger time by the Composer DAG.
      args = [
        "--date",
        "{{ ds }}",
        "--project",
        var.project_id,
      ]

      properties = {
        "spark.executor.memory"      = "4g"
        "spark.sql.shuffle.partitions" = "64"
      }
    }
  }
}
