# Sigrid on-premise: Analysis with Azure DevOps

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in Azure Pipelines, for both Azure DevOps (cloud) and Azure DevOps Server (on-premise installation), and how to receive Sigrid's feedback in pull requests. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows source code files from Azure DevOps (cloud) in the Code Explorer. This needs an OAuth registration in the Helm chart, see [connection to source code repositories](onpremise-kubernetes.md#g-optional-connection-to-source-code-repositories). In your CI pipeline, set `SIGRID_SOURCES_REGISTRATION_ID` to the key of that registration under `sigrid-api.config.repositories.data.registration` in the Helm chart, for example `azure-devops-onprem`. Without the registration, Sigrid shows an *Open in external VCS* (version control system) button instead.

For Azure DevOps Server, Sigrid shows an *Open in external VCS* button, which opens the file in Azure DevOps Server, see [source code links](onpremise-kubernetes.md#source-code-links-for-azure-devops-server-and-gerrit). No OAuth registration is needed.

## Storing variables

Store the secret `SIGRID_CI_TOKEN` as a secret variable (lock icon), in the pipeline's *Edit → Variables*.

If several pipelines use Sigrid, consider storing it in a [variable group](https://learn.microsoft.com/en-us/azure/devops/pipelines/library/variable-groups) instead, so you manage it in one place. In the Azure DevOps project, go to *Pipelines → Library → + Variable group*, for example named `sigrid`, and allow the pipelines in the group's *Pipeline permissions*. The pipeline then loads the group with `- group: sigrid` under `variables`. In Azure DevOps (cloud), you can also link the group to an Azure Key Vault.

Azure Pipelines does not pass secret variables to the job as environment variables, so map them in the `env` of the step, as in the example below. Azure DevOps has no `CICD_COMMENT_TOKEN`, see [pull request feedback](#pull-request-feedback).

Never put the value of a secret, such as `SIGRID_CI_TOKEN`, in the pipeline file: anyone who can read the repository can read it there.

The other variables, such as `CUSTOMER` and `SIGRID_URL`, are not secret. The examples set them in the pipeline file. You can also consider adding them to the variable group as normal variables; Azure Pipelines then passes them to the job automatically.

## Pull request feedback

Sigrid posts its feedback as a comment on the pull request, using the following variable:

| Variable | Description |
|---|---|
| `SYSTEM_ACCESSTOKEN` | The built-in access token of the pipeline. Map it with `SYSTEM_ACCESSTOKEN: $(System.AccessToken)`. You don't need `CICD_COMMENT_TOKEN`. |

Two Azure DevOps settings are easy to miss. Without them, no pipeline runs for pull requests, or Sigrid cannot create comments:

- **Build validation:** Azure DevOps does not run pipelines for pull requests by default. Enable this per branch with a build policy that uses *Build validation*. See the [Azure DevOps documentation](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops&tabs=browser#build-validation).
- **Build Service permission:** The `<project name> Build Service` user needs the *Contribute to pull requests* permission on the repository. See the [Azure DevOps documentation](https://learn.microsoft.com/en-us/azure/devops/repos/git/set-git-repository-permissions?view=azure-devops).

## Example pipeline

Add this pipeline to the repository, for example as `azure-pipelines.yml`:

{% raw %}
```yaml
trigger: none
pr:
  branches:
    include:
      - main
pool:
  vmImage: ubuntu-latest  # Azure DevOps Server: use a self-hosted pool, e.g. name: my-pool
variables:
  CUSTOMER: company_name
  SYSTEM: $(Build.Repository.Name)
  SIGRID_URL: https://sigrid.my-company.com
  SIGRID_VERSION: 1.0.20261120
  SIGRID_SOURCES_REGISTRATION_ID: azure-devops-onprem  # Azure DevOps (cloud) only
  # SIGRID_CI_TOKEN is a secret variable. Never put its value in this file.
jobs:
  - job: sigrid_publish
    container: 571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:${{ variables.SIGRID_VERSION }}
    steps:
      - checkout: self
      - script: run-analyzers --publish
        env:
          SIGRID_CI_TOKEN: $(SIGRID_CI_TOKEN)        # secret variables must be mapped
          SYSTEM_ACCESSTOKEN: $(System.AccessToken)  # used to post the pull request comment
```
{% endraw %}

This example does not contain all variables you may need, see [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables). For example, set `CICD_CA_CERT` if Azure DevOps Server uses a private CA. Replace the container image name if you use your own container registry.

## Sharing the pipeline with other teams

Instead of copying the pipeline into every repository, publish the job once as a [template](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/templates) in a shared repository, for example `sigrid-templates`. Teams then refer to it:

{% raw %}
```yaml
resources:
  repositories:
    - repository: templates
      type: git
      name: MyProject/sigrid-templates
jobs:
  - template: sigrid-publish.yml@templates
```
{% endraw %}

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
