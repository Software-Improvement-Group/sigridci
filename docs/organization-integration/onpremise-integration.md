# Sigrid On-Premise Integration

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This document covers everything you need to integrate Sigrid On-Premise in your environment. It also covers the functional differences between the SaaS version and the on-premise version, though these differences are relatively minor.

## High-level overview

From a deployment perspective, on-premise Sigrid consists of two "parts":

- **Sigrid** is the Sigrid web application, which you access from your browser.
- **Sigrid-Multi-Analyzer** runs within your development platform (e.g. GitHub). It analyzes your source code and sends the analysis to Sigrid.

<img src="../images/onpremise-overview.png" width="70%" />

- Sigrid On-Premise is based on [Docker containers](https://en.wikipedia.org/wiki/Docker_%28software%29). There are two types of containers:
  - Application containers that should be deployed permanently in a [Kubernetes](https://en.wikipedia.org/wiki/Kubernetes) cluster, based on a [Helm chart](https://helm.sh) that is provided by SIG.
  - Analysis containers that run from a build pipeline within your development platform.
- SIG provides the necessary images through a container registry. The section [obtaining Sigrid on-premise](#obtaining-sigrid-on-premise) contains more information on how you can obtain and update these Docker containers.
- Authentication is based on your identity provider, using [OpenID Connect](https://openid.net/developers/how-connect-works/). Alternatively, [SAML](https://en.wikipedia.org/wiki/SAML_2.0) or [LDAP](https://en.wikipedia.org/wiki/Lightweight_Directory_Access_Protocol) are also supported, through [Dex](https://dexidp.io/).
- Analyses are triggered from a build pipeline. Sigrid-Multi-Analyzer analyzes your source code and sends the analysis to Sigrid. Sigrid stores it in an [S3-compatible object store](https://aws.amazon.com/s3/) and starts an import job (Sigrid-Multi-Importer), which imports the results into a Postgres database, so they can be viewed in Sigrid.
- Sigrid sends feedback on the analysis back to Sigrid-Multi-Analyzer, which can post it as a comment on your merge or pull request. See [pull request comment feedback](onpremise-analysis.md#platform-specific-setup).
- The web interface and Sigrid Axis do not access the database directly. Their frontends call the Sigrid backend APIs, which read and write Postgres.
- Postgres holds two databases: `sigriddb` for the analysis results and the Open Source Health knowledge base, and `sigridauthdb` for users and permissions.
- Besides the web interface, developers can use Sigrid from their IDE. The optional Sigrid IDE plugins for [JetBrains](../integrations/jetbrains-extension.md), [VS Code](../integrations/vscode-extension.md) and [Mendix Studio Pro](../integrations/mendix-studio-pro-extension.md) connect to your on-premise Sigrid with an [authentication token](authentication-tokens.md).
- AI coding assistants, running in the IDE or in a terminal, connect to the optional Sigrid Axis MCP server.

In the diagram, blue marks the components of Sigrid Core and green marks the components of Sigrid Axis. Everything with a dark outline is provided by you.

Some Sigrid On-Premise features are *optional*.

The most commonly deployed optional features are:

- **Open Source Health (OSH)** - Provides vulnerability scanning and open source risk management. This service imports vulnerability data into Sigrid. The rest of Sigrid remains fully functional even if OSH is not enabled.
- **Source code view** - Displays source code within Sigrid for GitLab, GitHub and Azure DevOps (cloud), which requires an [OAuth](https://oauth.net/2/) connection to the repository. For Azure DevOps Server and Gerrit, Sigrid links to the file in the source code platform instead. See [connecting source code repositories](onpremise-kubernetes.md#g-optional-connection-to-source-code-repositories).
- **Custom CA certificates** - Supports organizations using internal certificate authorities.
- **AI Explanations** - Pre-generated explanations tailored to each finding type.
- **Sigrid Axis** - The product for agentic tooling, with its own web frontend on its own host name. See [Sigrid Axis for Sigrid On-Premise](onpremise-axis.md).
- **Sigrid Axis MCP server** - Integrates Sigrid's analysis into AI coding assistants. See [Sigrid Axis MCP server for Sigrid On-Premise](onpremise-mcp.md).

<img src="../images/onpremise-optional-features.png" width="70%" />

These features vary in their deployment complexity. Some require only a few configuration lines in your Helm values file, while others need additional container images or more service configuration. For deployment details, refer to [Kubernetes deployment](onpremise-kubernetes.md) and it's child pages.

## Prerequisites

Before deploying Sigrid On-Premise, ensure your environment meets the following prerequisites.

### Platform & Infrastructure
- Your infrastructure supports running applications on **Kubernetes**.
- You can run and manage a **PostgreSQL** database service.
  - Sigrid requires PostgreSQL, including a set of standard PostgreSQL extensions.
  - Several Linux distributions distribute PostgreSQL extensions in a separate package, even the extensions listed in the official PostgreSQL documentation. For that reason, we require that you install the PostgreSQL extensions as well; typically by installing a package named `postgresql-contrib` via your package manager.
  - You are able to maintain and update PostgreSQL according to the version policy in this documentation.

### Container & Network Access
- You allow outbound connections to pull Sigrid container images from an AWS ECR registry.
  - Images can be pulled directly or mirrored into your own container registry.
- All required services, including Postgres, the CI/CD platform, identity provider, S3-compatible object store, and container registry, must either be within the same network as the Sigrid deployment or be able to establish reliable inbound and outbound connections with it. This ensures seamless communication and data transfer between components.

### Version control and CI/CD

Sigrid-Multi-Analyzer runs in any CI/CD platform that can run Docker containers. What Sigrid can do with your source
code depends on your version control platform:

| Version control platform | Source code view | Merge or pull request feedback | Analysis setup |
|---|---|---|---|
| GitLab | In Sigrid | Yes | [GitLab CI/CD](onpremise-analysis-gitlab.md) |
| GitHub | In Sigrid | Yes | [GitHub Actions](onpremise-analysis-github.md) |
| Azure DevOps (cloud) | In Sigrid | Yes | [Azure DevOps](onpremise-analysis-azure-devops.md) |
| Azure DevOps Server | Link | Yes | [Azure DevOps](onpremise-analysis-azure-devops.md) |
| Gerrit | Link | Yes, with Jenkins as CI/CD platform | [Gerrit with Jenkins](onpremise-analysis-gerrit-jenkins.md) |

- **In Sigrid:** Sigrid fetches the file from the platform through an OAuth connection, and shows it in the Code Explorer next to the findings.
- **Link:** the Code Explorer shows an *Open in external VCS* (version control system) button, which opens the file in the platform in a new browser tab. Sigrid does not show the file itself. GitLab, GitHub and Azure DevOps (cloud) also show this button when no OAuth connection is configured.

Sigrid can analyze code from other version control platforms as well, but it does not show the source code or post feedback for them.

### Identity & Access Management
- You have an identity provider supporting one of the following protocols:
  - OpenID Connect
  - SAML
  - LDAP

### Object Storage
- You can provide an **S3-compatible object store**.
  - Sigrid uses this object store as an intermediate storage layer for analysis results.
  - Analysis jobs (running in your CI/CD pipeline) upload their results to this storage.
  - The Sigrid platform then retrieves and imports these results into the PostgreSQL database for processing and visualization.

### Operations & Maintenance
- You are prepared to update Sigrid regularly (at least monthly).
- You can provide remote access (e.g. screen sharing) or share logs for troubleshooting if needed.

### Knowledge & Ownership
- Your platform/support team has working knowledge of:
  - Kubernetes
  - Docker
  - PostgreSQL
  - Your CI/CD and version control platforms
  - Identity protocols (e.g. OpenID Connect)

## Obtaining Sigrid on-premise

The Docker containers that form Sigrid On-Premise are distributed via AWS ECR registry. You will receive an account that allows you to access the container registry. The full list of containers is described in [Docker image registry](onpremise-kubernetes.md#a-docker-image-registry).

As explained in the [high-level overview](#high-level-overview), Sigrid consists of several Docker containers. The container `sigrid-multi-analyzer` runs directly in your development platform's continuous integration pipelines, all other containers are deployed to your Kubernetes cluster. These steps are explained in more detail in the following sections.

## Installing and configuring on-premise Sigrid

As shown in the high-level overview, the on-premise version of Sigrid consists of two "blocks": The Sigrid application that is deployed within a Kubernetes cluster, and the Sigrid-Multi-Analyzer Docker container that is integrated within your development platform. 

Instructions for installing and configuring both parts are provided in the following pages:

- [Sigrid on-premise: Helm Chart configuration](onpremise-kubernetes.md)
- [Sigrid on-premise: Analysis configuration](onpremise-analysis.md)

## Updating Sigrid On-Premise to a new version

SIG releases the Sigrid Docker containers based on a [continuous delivery](https://en.wikipedia.org/wiki/Continuous_delivery) process. This means that changes are immediately released once they have successfully passed through the development process. We advise our clients on the best way to develop and operate their software, so we try to adhere to the same best practices that we recommend our clients. 

This does not necessarily mean you need to *immediately* pull the Docker containers after every release. However, you need to pull the latest versions of the Docker containers at least once a month. SIG does not provide support for versions of the Docker containers over a month old. Updating frequently reduces the "delta" between the current version and the new version, thereby reducing update risk. Once a month is merely the *minimum* update frequency, we actually recommend you update as frequently as possible.

Although Sigrid consists of several Docker containers, you will need to update them collectively. It is theoretically possible to update some containers without updating other containers, but this gets complicated very quickly and we don't recommend this way of working to our on-premise clients. So when you update Sigrid on-premise, you will need to update all Docker containers to the same version.

This also means SIG does not back-port any changes to older versions: If you want to access new features or bugfixes, you will need to update the Docker containers to the latest version. 

## Updating your environment

In addition to updating Sigrid itself, you will also need to periodically update your environment in which Sigrid runs. SIG uses the following support policy for infrastructure component versions:

- For Kubernetes, we support the latest 2 major versions. You can track the Kubernetes version history in [this overview](https://kubernetes.io/releases/).
- For Postgres, we also support the latest 2 major versions. You can track the Postgres version history in [this overview](https://www.postgresql.org/support/versioning/).

## Functional Differences and Limitations in Sigrid On-Premise

- Functional Differences:
  - Single-Tenant Architecture: The on-premise Sigrid distribution is single-tenant, which means you cannot create multiple "tenants." All systems and analyses are consolidated into a single portfolio. You can still use Sigrid's user management to assign access permissions to different users for specific systems, and organize users and system access by creating teams.
  - Source Code Publishing: You are required to run the analysis container in a development pipeline (or another Docker-capable environment) to publish your source code to Sigrid. SFTP uploads and manual uploads are not supported. For more details, read [here](onpremise-analysis.md).
  - Multi-Repo Systems: [Multi-repo systems](systems.md#sigrid-view-is-based-on-business-applications) are not supported. You are responsible for publishing source code from your development platform to Sigrid.
  - View Source Feature: The "view source" feature displays the current state of the file in your development platform, which may differ from the version that was analyzed by Sigrid.
  - Documentation and Academy Links: The documentation and academy links in the Sigrid user interface are configurable per deployment, so they can point to an internally mirrored documentation site or be hidden in air-gapped environments. By default they point to the public SIG sites. Both URLs must have a value: either both are set, or neither takes effect. To hide a single link, set its value to the literal string `"none"` instead of leaving it empty. See the [installation runbook](runbook-onpremise-installation.md#sigrid-api) for the Helm configuration.

- Technology Support Differences:
  - Supported technologies:
    - Outsystems: This technology is not supported.
  - Technology conversion configuration:
    - Mendix: Set the variable `CONVERT` to `mendix` in your CI pipeline job, and use `Mendixflow` as the language when manually defining a scope.
  - Open Source ecosystems support (for Open Source Health):
    - Maven: For most on-premise setups the use of Maven dependency tree files is required to effectively use OSH, for more details see [here](onpremise-osh-analysis.md)
  - Security analyzers:
    - Checkmarx: This security tool is not supported.

- Unavailable Features:
  - AI-based features: The following features are not available in Sigrid On-Premise, as they depend on AI services hosted within SIG infrastructure and are not part of, or accessible from, the on-premise deployment:
    - [Interactive AI Explanations](../reference/ai-explanations.md#genai-explanations)

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
