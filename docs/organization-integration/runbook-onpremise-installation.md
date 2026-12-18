# Runbook: Sigrid On-Premise Installation

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This documentation offers useful context on how to start configuring on-premise Sigrid, making it an excellent starting point for those unsure where to begin.

## Prerequisites

- You should have already read the other Sigrid On-Premise documentation.
- All pre-requisites from our public documentation are met.
- You have access to Software Improvement Group AWS ECR registry.

## Prepare for installation 

### (A) Prepare Container Images 

1. Get access to AWS ECR registry from SIG.
   - Please ask your SIG Project Lead/contact person.
   - Provide an email address.
   - A new user will be created in AWS.
2. To log in to AWS ECR registry as a Helm registry and pull the Helm chart, you will receive credentials. These can be used to generate a temporary password for the AWS ECR registry.

[Detailed instructions for accessing and using SIG's AWS ECR](onpremise-aws-ecr.md)

#### Situation 1: Using your own container registry

If your deployment is entirely air-gapped or you just want to use your own internal container registry; follow these steps to download images.

1. Pull all container images required:
   From the AWS ECR registry:
   - softwareimprovementgroup/ai-explanation-service (optional, required for AI explanations)
   - softwareimprovementgroup/auth-api
   - softwareimprovementgroup/auth-api-db-migration
   - softwareimprovementgroup/inbound-api
   - softwareimprovementgroup/osh-kb-updater (optional, required for Open Source Health)
   - softwareimprovementgroup/quality-model-service
   - softwareimprovementgroup/sigrid-api
   - softwareimprovementgroup/sigrid-api-db-migration
   - softwareimprovementgroup/sigrid-axis/frontend (optional, required for Sigrid Axis)
   - softwareimprovementgroup/sigrid-axis/metrics-aggregator (optional, required for Sigrid Axis)
   - softwareimprovementgroup/sigrid-frontend
   - softwareimprovementgroup/sigrid-integrations-onprem (optional, required for LDAP group synchronization and automated database initialization)
   - softwareimprovementgroup/sigrid-multi-analyzer
   - softwareimprovementgroup/sigrid-multi-importer

   Additionally, the following public images are required:
   - docker.io/nginx/nginx-unprivileged:mainline-alpine
   - public.ecr.aws/docker/library/redis:7.2.7-alpine
   - public.ecr.aws/docker/library/haproxy:3.0.8-alpine
   - public.ecr.aws/aws-cli/aws-cli:2.42.2 (required only when using the ECR pull secret refresher)
2. Tag the downloaded containers with their tag from AWS ECR registry (e.g. 1.0.20261120).
3. Re-tag and push the containers to your internal image registry.

#### Situation 2: Pulling images directly from SIG's AWS ECR Registry

If outbound connections are allowed, images can be automatically pulled from AWS ECR.

Ensure that a service account is activated to automatically refresh the ECR authorization token. This will allow direct access to SIG images from AWS ECR.
You can find the Helm configuration in the Installation section of this page under the header `ecrRepository`.

### (A) Prepare helm chart 

1. Helm login and pull the latest helm chart
1. Store the Helm chart under your version control, ensuring that clear text secrets, certificates, and passwords are not included in version control.
2. Use Kubernetes-native secrets, either managed directly in Kubernetes or via an external tool that creates and updates these secret objects.

[Detailed instructions for accessing and using SIG's AWS ECR](onpremise-aws-ecr.md)

### (B) Prepare DNS (sub)domain

1. Create a (sub)domain to use for your Sigrid deployment.
2. Create a TLS certificate and store it securely in Kubernetes.

### (C) Prepare PostgreSQL

1. In the helm chart directory `sigrid-stack/files`, there are two initialization scripts called `sigriddb-init` and `sigridauthdb-init`.
2. Replace passwords in the init scripts with ones you want to use and store them. You will need to provide them in the Helm charts at a later stage. 
3. Using `psql`, run the two database initialization scripts in the exact following order: `sigriddb-init` and then `sigridauthdb-init`.
4. Store the passwords securely in Kubernetes.

### (D) Prepare Identity Provider

When an OIDC compatible Identity Provider is available:
1. Create an OIDC integration in your Identity Provider.
2. Provide redirect URI (also called "login callback URL"). This is always `https://my-sigrid.example.com/rest/auth/login/oauth2/code/sigridmfa`, where `my-sigrid.example.com` is a placeholder for your (sub)domain on which the deployment of Sigrid will be hosted.
3. Sigrid requires three attribute claims: email, family_name, and given_name. Please add any missing claims manually if not provided by your Identity Provider.
4. Create a secret and store it securely in Kubernetes.
5. Bootstrap a Sigrid Admin

### (E) Provision Confidential Credentials for Sigrid API Operations
1. Create a 2048-bit RSA keypair: `openssl genpkey -out uwt_signing_key.pem -algorithm RSA -pkeyopt rsa_keygen_bits:2048`
2. Create a secret for system-onboarding
3. Store the confidential credentials securely in Kubernetes.
4. Create the inter-API-call secrets `authapi-calling-sigridapi` and `mcp-calling-sigridapi`, and set `create: false` for both. See [(E.3)](onpremise-kubernetes.md#e3-create-the-secrets-for-communication-between-sigrid-apis).

### (F) Prepare access to an S3-compatible object store 

1. Create a machine user in your object store.
2. Create an S3 bucket for importing analysis results.
3. Give the machine user access to read and write access to the bucket.
4. Store all relevant information in Kubernetes.

### (G) Optional: Prepare connection to source code repositories 

1. Register an OAUTH Application on every source code repository (server) you expect to connect to.
2. Store all relevant information in Kubernetes (client_id, client_secret).

### (H) Optional: Configure Custom Certificates
1. Add your custom certificates with the `customCertificates` option in the helm chart.
   1.  auth-api
   2.  sigrid-api
   3.  inbound-api.

## Sigrid Installation

### Create your deployment's values file

1. Your values file is a subset of the full helm chart. To make it manageable we've created an example-values.yaml which contains example values for everything that needs to be set.
2. Make a copy of example-values.yaml. E.g. custom-values.yaml.
3. Fill in the custom-values.yaml file.

Some sections of the values file are self-explanatory, while others may need additional context. Additionally, not all configurable values are included in the example. For a complete list of values that can be overridden, refer to the original Helm chart. 

Your copy of example-values.yaml however is enough to get a complete Sigrid deployment running. What do you need to know?

#### global:
{% raw %}
```yaml
  imageTag: "1.0.20261120"
```
{% endraw %}
Provide the tag of the containers you want to use.
It is important that the tag matches the tags used in Sigrid's Helm chart: all components of Sigrid must always use the same version.
{% raw %}
```yaml
  onPremise:
    customer: company
```
{% endraw %}
Provide a technical shortname for your company/team.
This will eventually be displayed in the address bar of Sigrid like so `https://my-sigrid.example.com/company`. 
At a later stage, it needs to be provided as a "CUSTOMER" environment variable to the analysis job in your CI pipeline. 
{% raw %}
```yaml
  onPremise:
    administrators:
      - admin@company.com
```
{% endraw %}
Provide an email address to bootstrap the very first user in Sigrid.
The email address should match the user's email in the connected IdP.
Note that this initial admin user will have full access to the entire portfolio. Once Sigrid is fully configured, you can invite another person as an Admin and, if desired, remove or demote the initial admin user to a regular user.

A secret for accessing the object store, and the necessary configuration settings, can be configured as follows.

{% raw %}
```yaml
global:
  onPremise:
    objectStore:
      bucketName: "example-bucket"
      forcePathStyle: "true" # Use path-style access to prevent bucket-specific hostnames
      endpoint: "https://minio.my-company.com"
      region: "us-east-1"
      secret:
        create: true
        data:
          AWS_ENDPOINT_URL: "https://minio.my-company.com"
          AWS_FORCE_PATH_STYLE: true  # Use path-style access to prevent bucket-specific hostnames
          AWS_REGION: "us-east-1"
          AWS_ACCESS_KEY_ID: ""
          AWS_SECRET_ACCESS_KEY: ""
```
{% endraw %}


{% raw %}
```yaml
  imagePullSecrets:
    - name: sigrid-ecr-image-pull-secret
```
{% endraw %}
Here we can provide a Kubernetes native secret which contains the credentials for pulling images from AWS ECR registry to your cluster. If you're using your internal container registry, use the corresponding secret for that registry(if it has any). If your environment allows outbound connections and you want to use the SIG AWS ECR directly, use `sigrid-ecr-image-pull-secret`.

{% raw %}
```yaml
   onPremise:
     ecrRepository:
           enabled: true
           sigCustomerAccessSecret:
             data:
               AWS_ACCESS_KEY_ID: "AWS_ACCESS_KEY_ID"
               AWS_SECRET_ACCESS_KEY: "AWS_SECRET_ACCESS_KEY"
```
{% endraw %}

This service is disabled by default, but if you want to pull images from AWS ECR registry directly you should enable this service. Please use `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` provided by SIG.

[Detailed instructions for accessing and using SIG's AWS ECR](onpremise-aws-ecr.md)

#### nginx:

If your deployment is air-gapped, adjust the values below.

{% raw %}
```yaml
image.registry: ""
image.repository: "nginx/nginx-unprivileged"
```
{% endraw %}
Provide full URL to your registry and container image.
{% raw %}
```yaml
image.tag: "mainline-alpine"
```
{% endraw %}
Provide the tag you used to push this image to your registry. 

#### auth-api:

To enable Sigrid to generate Sigrid CI tokens, create a 2048-bit RSA key pair (for example, using OpenSSL). The key must be in PEM format.

{% raw %}
```yaml
auth-api:
  config:
    unattendedWorkflowTokens:
      create: true
      data:
        issuer-uri: "https://my-sigrid.example.com/rest/auth"
        private-key: |
          -----BEGIN PRIVATE KEY-----
          MIIEvg ...
          (many lines omitted from the keypair created in step 1)  
          -----END PRIVATE KEY-----
```
{% endraw %}

A required secret must be created in the auth-api (see also inbound-api). This enables Sigrid to automatically grant access to uploader for the onboarded system. 

{% raw %}
```yaml
auth-api:
  config:
    onboarding:
      create: true
      secretName: my-system-onboarding-secret
      data:
        secret: "example"
```
{% endraw %}

These values can be retrieved using the GUI or .well-known endpoint of your Identity Provider.

{% raw %}
```yaml
config.oauth2.resourceServer.data.issuer-uri: "https://my-idp.example.com" 
config.oauth2.resourceServer.data.jwk-set-uri: "https://my-idp.example.com/jwks.json" 
config.oauth2.provider.sigridmfa.issuer-uri: "https://my-idp.example.com" 
```
{% endraw %}

#### sigrid-api:

Optionally, you can configure the documentation and academy links shown in the Sigrid user interface. If you do not configure anything, the Helm chart defaults shown below apply and the links point to the public SIG sites. In air-gapped environments you can point them to an internally mirrored documentation site, or hide a link by setting its value to the literal string `"none"` (case-insensitive).

{% raw %}
```yaml
sigrid-api:
  config:
    sigridConfigurableMetaURLs:
      documentationUrl: "https://docs.sigrid-says.com"
      academyUrl: "https://academy.sigrid-says.com"
```
{% endraw %}

Note that both URLs must have a value: either both are set, or neither takes effect. If either one is set to an empty value or `null`, the entire configuration is omitted and *both* links are hidden. To hide a single link, set its value to the literal string `"none"` instead of leaving it empty; the other link keeps working normally.

#### inbound-api:

To enable Sigrid to automatically grant access to uploader for onboarded system, a secret must be passed to the inbound-api (see also auth-api).

{% raw %}
```yaml
inbound-api:
  config:
    authApi:
      onboarding:
        create: false
        secretName: my-system-onboarding-secret
```
{% endraw %}

A secret for accessing the object store can be configured as follows.

{% raw %}
```yaml
inbound-api:
  config:
    importJob:
      objectStoreSecret:
        create: true
        data:
          AWS_ENDPOINT_URL: "https://minio.my-company.com"
          AWS_FORCE_PATH_STYLE: true  # Use path-style access to prevent bucket-specific hostnames
          AWS_REGION: "us-east-1"
          AWS_ACCESS_KEY_ID: ""
          AWS_SECRET_ACCESS_KEY: ""
```
{% endraw %}

### *-service:

The secrets provided below are configured to allow the Sigrid API to communicate with downstream APIs. If these secrets are modified, please ensure that they are updated across all services, as they are associated with a single user.

{% raw %}
```yaml
config.secret.data.username: "example"
config.secret.data.password: "example" 
```
{% endraw %}

#### config.redis:

The secrets provided below are configured to allow Sigrid to communicate with Redis. 
They will work as is but can be modified.

{% raw %}
```yaml
redis.data.password: "example-password" 
redis.data.sentinel-password: "example-password" 
```
{% endraw %}
If you want to use a self-provided redis server, also adjust `host: ""`

## Install helm chart
We assume that your Kubernetes cluster is ready and that you have created a namespace. There are several ways to install a Helm chart. One common method is as follows: `helm upgrade --install <deployment-name> <helm-chart-path> -n <namespace> --values <values-file-path>`

For example, to install the Sigrid deployment, you can use: `helm upgrade --install sigrid-onprem ./sigrid-stack -n sigrid --values ./sigrid-stack/custom-values.yaml`

## Check your Deployment

- Monitor your deployment to see if any pods or services have problems starting
- If so, please tail the logs and see what's going on.
- Remedy the error by adjusting the custom values file.

If you're using command line to install the helm chart you can repeat the command from earlier.

Once your deployment is running the 'administrator' provided in your custom-values should be able to login to Sigrid.

You can now start inviting more people to Sigrid if so desired.

## Setup a test analysis pipeline

### Create a Sigrid Token

- Login to Sigrid.
- Under User Settings, create a Sigrid Token.

### Setup your project

- Login to e.g. GitLab.
- Create a GitLab access token with the `api` scope, so Sigrid can post its feedback as a merge request comment. See [merge request feedback](onpremise-analysis-gitlab.md#merge-request-feedback).
- Browse to your test project.
  - For efficient Sigrid setup, use a minimal test project in the CI pipeline. This allows for quicker iterations. Once configured correctly, you can analyze any project size.
- Create a test-branch.
- Create a pipeline.
  - Example test pipeline, with all values written in the file. Use the image tag that matches `imageTag` in the Helm chart, and replace the image name if you use your own container registry.
    {% raw %}
    ```yaml
    sigrid-publish:
      rules:
        - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
      variables:
        CUSTOMER: "company_name"
        SYSTEM: "$CI_PROJECT_NAME"
        SIGRID_URL: "https://sigrid.my-company.com"
        SIGRID_CI_TOKEN: "your-sigrid-token"  # test only, see below
        CICD_COMMENT_TOKEN: "your-gitlab-token"  # test only, see below
        SIGRID_SOURCES_REGISTRATION_ID: "gitlab-onprem"
      image:
        name: "571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:1.0.20261120"
      script:
        - "run-analyzers --publish"
    ```
    {% endraw %}
  - **Only use this for a first test.** Never put `SIGRID_CI_TOKEN` or `CICD_COMMENT_TOKEN` in the pipeline file in production: anyone who can read the repository can read them. Remove the tokens from the file after testing, and revoke them in Sigrid and GitLab. For production, store them as masked CI/CD variables, see [analysis with GitLab CI/CD](onpremise-analysis-gitlab.md), which also covers merge request feedback and other platforms.
- Optional: Create an analysis scope.
  - By default, a scope file is generated and used for analysis. In many cases, this is sufficient. If you want more control over the analysis results, 
    for example, to include or exclude certain file extensions or folders, you can define your own scope.
  - Create a `sigrid.yaml` file in the root of your test project.
  - Comprehensive documentation can be found here: [Analysis-scope-configuration](../reference/analysis-scope-configuration.md)
- Commit changes to your test project.
- Open a merge request from the test-branch, so the pipeline runs.
- Check that Sigrid posts its feedback as a comment on the merge request.

### Verify a successful analysis

- Monitor any importer pods on your deployment, once it's finished the analysis and import to Sigrid is done.
- Login to Sigrid and verify you can now see a system.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
