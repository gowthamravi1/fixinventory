# fix-plugin-gcp
An GCP collector plugin for Fix.

## Backup for GKE

The plugin can collect information about [Backup for GKE](https://cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke) by querying the `gkebackup` API. The service account used for collection requires the `roles/gkebackup.viewer` IAM role.

To inspect backups manually, run:

```bash
gcloud beta container backup-restore backups list --project <PROJECT_ID> --location <LOCATION> --format json
```

## License
See [LICENSE](../../LICENSE) for details.
