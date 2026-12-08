# Sigrid on-premise: Analysis with GitLab CI/CD

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in GitLab CI/CD, and how to receive Sigrid's feedback in merge requests. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows source code files from GitLab in the Code Explorer. This needs an OAuth registration in the Helm chart, see [connection to source code repositories](onpremise-kubernetes.md#g-optional-connection-to-source-code-repositories). In your CI pipeline, set `SIGRID_SOURCES_REGISTRATION_ID` to the key of that registration under `sigrid-api.config.repositories.data.registration` in the Helm chart, for example `gitlab-onprem`. Without the registration, Sigrid shows an *Open in external VCS* (version control system) button instead.

## Storing variables

Store the secrets `SIGRID_CI_TOKEN` and `CICD_COMMENT_TOKEN` as masked CI/CD variables, in the project's *Settings → CI/CD → Variables*.

If several projects use Sigrid, consider storing them at a higher level instead, so you manage them in one place:

- **Group:** in the group's *Settings → CI/CD → Variables*. All projects in the group and its subgroups inherit them.
- **Instance:** on GitLab Self-Managed, an administrator can add variables for all projects in *Admin → Settings → CI/CD → Variables*.

Do *not* mark them as protected, otherwise they are not available in merge request pipelines from unprotected branches. GitLab passes CI/CD variables to the job as environment variables, so the pipeline file doesn't have to refer to them.

Never put the value of a secret, such as `SIGRID_CI_TOKEN` or `CICD_COMMENT_TOKEN`, in the pipeline file: anyone who can read the repository can read it there.

The other variables, such as `CUSTOMER` and `SIGRID_URL`, are not secret. The example sets them in the pipeline file. You can also consider storing them as group variables, so you don't repeat them in every project.

## Merge request feedback

Sigrid posts its feedback as a comment on the merge request, using the following variable:

| Variable | Description |
|---|---|
| `CICD_COMMENT_TOKEN` | GitLab access token with the `api` scope. |

To create the token:

- Create a [group or project access token](https://docs.gitlab.com/ee/user/project/settings/project_access_tokens.html), or a personal access token of a user per person or per team, with the `api` scope. The token needs a role that can comment on merge requests in the projects, such as *Reporter* or higher.
- Store it as the masked `CICD_COMMENT_TOKEN` variable, see [storing variables](#storing-variables).

Sigrid detects merge request pipelines through the `CI_MERGE_REQUEST_IID` variable. GitLab only sets this variable in merge request pipelines, so the analysis job needs a rule that runs it there, as in the example below.

## Example pipeline

Add this job to the `.gitlab-ci.yml` of the project:

{% raw %}
```yaml
sigrid-publish:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
  variables:
    CUSTOMER: "company_name"
    SYSTEM: "$CI_PROJECT_NAME"
    SIGRID_URL: "https://sigrid.my-company.com"
    SIGRID_VERSION: "1.0.20261120"
    SIGRID_SOURCES_REGISTRATION_ID: "gitlab-onprem"
    # SIGRID_CI_TOKEN and CICD_COMMENT_TOKEN are masked CI/CD variables. Never put their values in this file.
  image:
    name: "571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:$SIGRID_VERSION"
  script:
    - "run-analyzers --publish"
```
{% endraw %}

This example does not contain all variables you may need. For example, add `SIGRID_CA_CERT` and `CICD_CA_CERT` if Sigrid or GitLab uses a private CA. See [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables) for the full list. Replace the container image name if you use a copy of the image in your own registry.

## Sharing the pipeline with other teams

Instead of copying the job into every project, publish it once as a [CI/CD component](https://docs.gitlab.com/ee/ci/components/), for example in a project `my-group/sigrid-templates`. Teams then only include the component, and you can update the job in one place.

Create `templates/sigrid-publish.yml` in that project:

{% raw %}
```yaml
spec:
  inputs:
    system:
      default: "$CI_PROJECT_NAME"
    stage:
      default: test
    sigrid_version:
      default: "1.0.20261120"
---
sigrid-publish:
  stage: $[[ inputs.stage ]]
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
  variables:
    CUSTOMER: "company_name"
    SYSTEM: "$[[ inputs.system ]]"
    SIGRID_URL: "https://sigrid.my-company.com"
    SIGRID_SOURCES_REGISTRATION_ID: "gitlab-onprem"
    # SIGRID_CI_TOKEN and CICD_COMMENT_TOKEN are masked CI/CD variables. Never put their values in this file.
  image:
    name: "571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:$[[ inputs.sigrid_version ]]"
  script:
    - "run-analyzers --publish"
```
{% endraw %}

Each team then adds this to its `.gitlab-ci.yml`:

{% raw %}
```yaml
include:
  - component: $CI_SERVER_FQDN/my-group/sigrid-templates/sigrid-publish@main
    inputs:
      system: "my-system"

sigrid-publish:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```
{% endraw %}

The rule has to be repeated in the project's own `.gitlab-ci.yml`: GitLab only creates [merge request pipelines](https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/) when that file has a matching rule. A rule that only comes from an `include`, such as a component, is not enough.

The component holds the values that are the same for all projects, so you update the Sigrid version in one place: the `sigrid_version` input. The secrets still come from the CI/CD variables of each project or its group, so the component contains no secrets. CI/CD components need GitLab 17.0 or later. On older versions, put the job in a normal YAML file in the shared project, and include it with [`include: project`](https://docs.gitlab.com/ee/ci/yaml/#includeproject).

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
