# Sigrid On-Premise: Release Notes

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page lists Sigrid release notes that are noteworthy for on-premise deployments, either because they are specific to on-premise or because they require additional steps beyond the standard update.

A new Helm chart is released with every Sigrid release. Most updates only require updating the Sigrid and Sigrid-Multi-Analyzer container images. This page highlights changes that require additional attention, such as:
- New or changed Helm configuration options
- Infrastructure or dependency changes
- Breaking changes affecting installation or upgrades
- Fixes or features specific to on-premise deployments

For a complete overview of all Sigrid changes, refer to the [general release notes](../reference/release-notes.md).

The Helm chart is published under the name `sigrid-stack`.

### Release 1.0.20261224

**Action required:** This release upgrades the Redis-HA Helm chart in `sigrid-stack`. Its labels changed, so a normal `helm upgrade` fails on the Redis HAProxy Deployment. Redis' on-disk format also changes, so an older Redis version cannot read the data. Read the details below before you update.

**Impact:** After the upgrade, all users are logged out once and must log in again. Rate-limit counters in Redis are reset, which has no lasting effect.

<details markdown="1">
<summary>Details</summary>

**Required step: Recreate the Redis HAProxy Deployment.** The labels of the HAProxy Deployment changed, and the label selector of a Deployment is immutable. Without extra steps, `helm upgrade` fails on this Deployment. To prevent downtime, remove the Deployment without cascading, so its ReplicaSet and pods keep running and keep serving Redis traffic during the update:

1. Before the update, delete the Redis HAProxy Deployment without deleting its ReplicaSet and pods:
```
kubectl delete deployment <release-name>-redis-ha-haproxy -n sigrid --cascade=orphan
```
2. Update the Sigrid Helm chart. This creates the new HAProxy Deployment with the new labels, which starts its own pods.
3. Once the new HAProxy pods are ready, remove the old ReplicaSet, which also removes the old pods:
```
kubectl get replicaset -n sigrid
kubectl delete replicaset <old-redis-ha-haproxy-replicaset> -n sigrid
```

The old ReplicaSet is the one that is no longer owned by a Deployment. Use `kubectl get replicaset -n sigrid -o wide` to verify which ReplicaSet belongs to the old pods before deleting it.

**Caveat 2: The format of Redis' storage on disk has changed.** After the upgrade, Redis writes its data in an updated on-disk format. The older Redis version cannot read this format, so **the upgrade cannot easily be reverted**. A rollback may require restoring a backup of the Redis persistent volumes, so create a backup before you update.

If Redis does not become healthy after the update, the easiest way to stabilize the Sigrid deployment is to remove the `redis-ha-server` StatefulSet and its persistent volume claims, and let the Helm chart recreate them:
```
kubectl delete statefulset <release-name>-redis-ha-server -n sigrid
kubectl delete pvc -n sigrid -l app=redis-ha
helm upgrade <release-name> <chart> -n sigrid -f <values-file>
```

Removing the persistent volume claims deletes the Redis data. This means the session state of users who are currently logged in is lost, so these users need to log in again. No other Sigrid data is stored in Redis.

**Actions:** Delete the Redis HAProxy Deployment with `--cascade=orphan`, then update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Afterwards, remove the old HAProxy ReplicaSet.
</details>

### Release 1.0.20261217

**Action required:** This release adds two secrets that Sigrid APIs use to call each other: `authapi-calling-sigridapi` and `mcp-calling-sigridapi`. Create both before you update, and set `create: false` for both. See [(E.3) Create the Secrets for Communication Between Sigrid APIs](onpremise-kubernetes.md#e3-create-the-secrets-for-communication-between-sigrid-apis).

<details markdown="1">
<summary>Details</summary>

**Actions:** Create both secrets in the Sigrid namespace, set `create: false` for both under `sigrid-api.config`, then update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image.
</details>

### Release 1.0.20261204

**Improved:** Security analysis in Sigrid-Multi-Analyzer is faster. It now uses incremental analysis by default, so it only analyzes what changed since the previous analysis. The incremental speed-up starts from the second analysis with this release: a reference to the results needs to be stored first for next analyses to build on.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required.
</details>

### Release 1.0.20261120

**Security:** This release addresses the upstream nginx vulnerabilities known as "NGINX2Root" (CVE-2026-123007 and related CVEs) in the two places where Sigrid uses nginx:
- The `sigrid-frontend` and `sigrid-axis/frontend` images have been rebuilt on a patched nginx base image.
- The nginx reverse proxy in `sigrid-stack` now uses the public image `nginx/nginx-unprivileged` by default, instead of `nginxinc/nginx-unprivileged`. The `nginxinc` location is deprecated: newer nginx versions, including the patched one, are only published under `nginx`. Please start using the new location.

<details markdown="1">
<summary>Details</summary>

The new default for the nginx reverse proxy in the `sigrid-stack` Helm chart:

{% raw %}
```yaml
nginx:
  image:
    registry: "docker.io"
    repository: "nginx/nginx-unprivileged"
    tag: "mainline-alpine"
```
{% endraw %}

This is not a breaking change, but whether you need to act depends on where your deployment gets the nginx image from:
- **You use the chart default:** No configuration changes required. After the Helm chart update, the nginx pods pull the image from the new location.
- **You publish the public images to your internal registry (for example because your deployment is air-gapped):** Updating the Helm chart does not update the copy in your registry. Pull `nginx/nginx-unprivileged:mainline-alpine` again, publish it to your internal registry, and point `nginx.image.repository` to it. If you only override `nginx.image.registry`, make sure the image is available under the new repository path `nginx/nginx-unprivileged`, otherwise the new nginx pods cannot pull their image.

To verify, check the nginx version of the reverse proxy. It should report 1.31.9 or later:

```bash
kubectl exec deploy/<release-name>-sigrid-stack-nginx -n sigrid -- nginx -v
```

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. If you publish `nginx-unprivileged` to your internal registry, also update that image from the new location as described above.
</details>

### Release 1.0.20261012

**New:** [Sigrid Axis](onpremise-axis.md) is now available for on-premise deployments. The Axis frontend is a new optional subchart of `sigrid-stack`, disabled by default. When enabled, it automatically deploys the Axis metrics aggregator cronjob, which aggregates the metrics shown in Axis. The aggregator is required for Axis, but can be temporarily disabled when troubleshooting.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required unless you want to enable Sigrid Axis, in which case follow the [setup instructions](onpremise-axis.md).
</details>

### Release 1.0.20260918

**New:** The Sigrid MCP server is now available as an optional `mcp` subchart of `sigrid-stack`, disabled by default. See [Sigrid MCP server for Sigrid On-Premise](onpremise-mcp.md) for how to enable it.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required unless you want to enable the MCP server, in which case follow the [setup instructions](onpremise-mcp.md).
</details>

### Release 1.0.20260713

**New:** The documentation and academy links shown in the Sigrid user interface are now configurable per deployment. This allows air-gapped environments to point the links to an internally mirrored documentation site, or to hide them entirely.

**New:** Sigrid administrators can now set a custom support email address for their organization via the Sigrid user interface ("Portfolio Settings" → "Metadata"). When no address is set, Sigrid shows the default SIG support address (`support@softwareimprovementgroup.com`). This is a setting within Sigrid itself, not a Helm value. See the [organization metadata documentation](metadata.md#organization-level-metadata) for details.

<details markdown="1">
<summary>Details</summary>

The documentation and academy URLs are configured in the `sigrid-api` chart (chart version 0.3.2 and later):

{% raw %}
```yaml
sigrid-api:
  config:
    sigridConfigurableMetaURLs:
      documentationUrl: "https://docs.sigrid-says.com"
      academyUrl: "https://academy.sigrid-says.com"
```
{% endraw %}

The values above are the defaults from the Helm chart. Behavior to be aware of:
- If you do not configure anything, the defaults apply and the links point to the public SIG documentation and academy sites, as before. You only need to touch this configuration if you want different URLs or want to hide the links.
- Both URLs must have a value: either both are set, or neither takes effect. If either one is set to an empty value or `null`, the entire configuration is omitted and *both* links are hidden.
- To hide a single link, set its value to the literal string `"none"` (case-insensitive) instead of leaving it empty. The other link keeps working normally.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required unless you want to override the default URLs.
</details>

### Release 1.0.20260701 - BREAKING CHANGE

**Change:** The bundled Bitnami `postgresql` subchart has been removed from `sigrid-stack`. **Only impactful if your deployment had `postgresql.enabled: true`** — the standard PostgreSQL setup ([your own database](onpremise-kubernetes.md#c-postgresql), initialized manually with `psql` or automatically via [`global.onPremise.postgresInit`](onpremise-automated-database-initialization.md)) is unchanged.

<details markdown="1">
<summary>Details</summary>

**Breaking:** On `helm upgrade`, the bundled Postgres pod and Service are torn down, _if_ you had this enabled; the data volume is left behind but no longer attached to anything.

**Actions:** Before upgrading, provide your own PostgreSQL, migrate the data, and update the application database URLs.
</details>

### Release 1.0.20260622

**Fixed:** The Sigrid Multi-Analyzer now fails early when a system has been deactivated in the Sigrid system settings page, instead of proceeding with the analysis and failing with a confusing error.

**Fixed:** Custom CA certificates were not being passed through to the feedback step, causing TLS failures when posting PR/MR comments on platforms configured with a custom certificate.  The `SIGRID_CA_CERT` value (or the new `CICD_CA_CERT` if set) is now forwarded correctly. A dedicated `CICD_CA_CERT` variable is now available if your CI/CD platform uses a different certificate than Sigrid itself.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required.
</details>

### Release 1.0.20260616

**Fixed:** The Sigrid Multi-Analyzer now validates your Sigrid credentials and configuration *before* starting an analysis. The pipeline job now fails fast with a clear message when the `SIGRID_CI_TOKEN` is missing or incomplete, when the configured system name is invalid, or when the token does not have access to the system (HTTP 401/403). When the system does not exist in Sigrid yet, the job clearly reports that it will be on-boarded on the first analysis, instead of failing with a confusing error.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required.
</details>

### Release 1.0.20260613

**Fixed:** The support page in the Sigrid UI now shows the Sigrid version number for on-premise deployments. Previously only a commit SHA was shown.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required.
</details>

### Release 1.0.20260529

**Fixed:** Sigrid Multi-Analyzer now respects analyzer enabled/disabled flags in `sigrid.yaml`. DependencyChecker properly receives scope settings for blocklist enforcement.

<details markdown="1">
<summary>Details</summary>

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required.
</details>

### Release 1.0.20260518

**Fixed:** Fixed console errors caused by missing Matomo analytics stub in on-premises deployments without a Matomo instance.

<details markdown="1">
<summary>Details</summary>

**Note:** This fix is transparent to existing deployments. A new Helm value `nginx.config.fragment.location.matomo` is available for on-prem deployments that want to configure their own Matomo instance.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. No configuration changes required unless want to make use of Matomo.
</details>

### Release 1.0.20260512

**Updated:** The LDAP group sync integration now removes Sigrid users that are no longer present in LDAP by default. See the [on-premise documentation](../organization-integration/onpremise-ldap-group-sync.md) for more information.

<details markdown="1">
<summary>Details</summary>

**Note:** This behavior is controlled by the new `--remove-users` flag, which is now enabled by default alongside `--override-groups`. It can be disabled by overriding the `args` list in the Helm configuration values.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Review the default `args` if you want to opt out of automatic user removal.
</details>

### Release 1.0.20260421 - BREAKING CHANGE

From now on, we're aligning the version number of Helm chart releases with container image tags. So both now follow a unified, date-based versioning scheme. All future releases use the format `1.0.YYYYMMDD`, aligned with the Sigrid container release versioning.

**Change:** Sigrid-Multi-Analyzer no longer connects directly to S3-compatible object storage. This simplifies the pipeline job but requires updates to the Helm configuration.

<details markdown="1">
<summary>Details</summary>

**Fixed:** Configuration values from `global.onPremise` only needed for `Job` pods are no longer passed to the API pods. During upgrading, this may show a diff as the unnecessary configuration values will be removed from `ConfigMap`s used by the API pods. Specifically, `ecrRepository`, `oshKbUpdater`, `ldapGroupSync` and `postgresInit` will disappear from those `ConfigMap`s, if those keys were already configured under `global.onPremise`.

**Breaking:** This change requires Sigrid and Sigrid-Multi-Analyzer version `1.0.20260421` or later and requires the actions below.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image before deploying.
1. Update Sigrid Helm chart to version 1.0.20260421, or greater.
2. Update Helm configuration.
   - For the expected configuration, see [Kubernetes deployment](../organization-integration/onpremise-kubernetes.md#f1-configure-the-object-store).
   - Remove deprecated configuration from Helm values: `inbound-api.config.importJob.objectStoreSecret`.
   - Update `global.imageTag` or `image.tag` for individual services.
3. Clean up pipeline job configuration.
   - Update `$SIGRID_VERSION`.
   - Remove all legacy object store settings from the Sigrid pipeline job, including:
     - `BUCKET`
     - `AWS_FORCE_PATH_STYLE`
     - `AWS_REGION`
     - `AWS_ACCESS_KEY_ID`
     - `AWS_SECRET_ACCESS_KEY`
     - `AWS_CA_BUNDLE`
</details>

### Release 0.4.14

**Added:** Database initialization for on-premise Sigrid can now also be performed automatically.
If you are interested in using this feature, please refer to the [feature page](../organization-integration/onpremise-automated-database-initialization.md).

<details markdown="1">
<summary>Details</summary>

**Note:** This feature requires Sigrid and Sigrid-Multi-Analyzer version 1.0.20260309 or later; newer versions can be used, but the feature won't work on earlier releases.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Update the Helm configuration to enable this new feature.
</details>

### Release 0.4.13 - BREAKING CHANGE

**Change:** Newly onboarded systems now automatically grant access to the uploader. Previously, access had to be granted manually. After updating the Helm chart and container images, this step is handled automatically.

<details markdown="1">
<summary>Details</summary>

**Breaking:** This Helm chart version is required to deploy Sigrid and Sigrid-Multi-Analyzer 1.0.20260225 or later. Helm chart and container versions must always be released together.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image.
For required configuration changes, see [these instructions](../organization-integration/onpremise-kubernetes.md#e2-create-a-secret-to-authorize-sigrid-system-configuration).
</details>

### Release 0.4.12

**Updated:** LDAP group synchronization now allows the group membership attribute to be configured.
If you are interested in using this feature, please refer to the [feature page](../organization-integration/onpremise-ldap-group-sync.md).

<details markdown="1">
<summary>Details</summary>

**Note:** This enhancement requires Sigrid and Sigrid-Multi-Analyzer version 1.0.20260224 or later; newer versions can be used, but the feature won't work on earlier releases.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Update the Helm configuration to enable this feature.
</details>

### Release 0.4.11

**Added:** On-premise Sigrid now supports automatic LDAP group synchronization. See the [on-premise documentation](../organization-integration/onpremise-ldap-group-sync.md) for more information.

<details markdown="1">
<summary>Details</summary>

**Note:** This feature requires Sigrid and Sigrid-Multi-Analyzer version 1.0.20260223 or later; newer versions can be used, but the feature won't work on earlier releases.

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Update the Helm configuration to enable this new feature.
</details>

### Release 0.4.10

**Added:** Open Source Health is now available in on-premise Sigrid. See the [on-premise instructions](../organization-integration/onpremise-osh-knowledgebase-updater.md) for how to set this up.

<details markdown="1">
<summary>Details</summary>

**Note:** This feature requires Sigrid and Sigrid-Multi-Analyzer version 1.0.20251222 or later; newer versions can be used, but the feature won't work on earlier releases.
For an overview of OSH capabilities, see the [system features page](../capabilities/system-open-source-health.md).
End users are recommended to also read the [on-premise OSH analysis guide](../organization-integration/onpremise-osh-analysis.md).

**Actions:** Update the Sigrid Helm chart, Sigrid deployment images, and Sigrid-Multi-Analyzer image. Update the Helm configuration to enable this feature.
For required configuration changes, see [the OSH knowledge base updater instructions](../organization-integration/onpremise-osh-knowledgebase-updater.md).
</details>

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
