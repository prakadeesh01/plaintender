output "cloud_run_url" {
  value = google_cloud_run_v2_service.app.uri
}

output "gcp_project_id" {
  value = var.project_id
}

output "wif_provider" {
  value = google_iam_workload_identity_pool_provider.github.name
}

output "deployer_email" {
  value = google_service_account.deployer.email
}

output "artifact_registry" {
  value = "${var.region}-docker.pkg.dev/${var.project_id}/${var.service_name}"
}
