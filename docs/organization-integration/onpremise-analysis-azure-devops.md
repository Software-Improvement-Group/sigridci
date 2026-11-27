# Sigrid on-premise: Analysis with Azure DevOps

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in Azure Pipelines, for both Azure DevOps (cloud) and Azure DevOps Server, and how to receive Sigrid's feedback in pull requests. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows source code files from Azure DevOps (cloud) in the Code Explorer. This needs an OAuth registration in the Helm chart, see [connection to source code repositories](onpremise-kubernetes.md#g-optional-connection-to-source-code-repositories). Set `SIGRID_SOURCES_REGISTRATION_ID` to the ID of that registration, unless it is the only one in the Helm chart. Without the registration, Sigrid shows an *Open in external VCS* button instead.

For Azure DevOps Server, Sigrid shows an *Open in external VCS* button, which opens the file in Azure DevOps Server, see [source code links](onpremise-kubernetes.md#source-code-links-for-azure-devops-server-and-gerrit). No OAuth registration is needed.

## Storing variables

Store the secret `SIGRID_CI_TOKEN` as a secret variable (lock icon), in the pipeline's *Edit → Variables*.

If several pipelines use Sigrid, consider storing it in a [variable group](https://learn.microsoft.com/en-us/azure/devops/pipelines/library/variable-groups) instead, so you manage it in one place. In the Azure DevOps project, go to *Pipelines → Library → + Variable group*, for example named `sigrid`, and allow the pipelines in the group's *Pipeline permissions*. The pipeline loads the group with `- group: sigrid`, as in the examples below. In Azure DevOps (cloud), you can also link the group to an Azure Key Vault.

Azure Pipelines does not pass secret variables to the job as environment variables, so map them in the `env` of the step, as in the examples below. Azure DevOps has no `CICD_COMMENT_TOKEN`, see [pull request feedback](#pull-request-feedback).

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

## Example pipeline for Azure DevOps (cloud)

Add this pipeline to the repository, for example as `azure-pipelines.yml`:

{% raw %}
```yaml
trigger: none
pr:
  branches:
    include:
      - main
pool:
  vmImage: ubuntu-latest
variables:
  # Secrets: SIGRID_CI_TOKEN is a secret variable, here from a variable group. Never put its value in this file.
  - group: sigrid
  - name: CUSTOMER
    value: company_name
  - name: SYSTEM
    value: $(Build.Repository.Name)
  - name: SIGRID_URL
    value: https://sigrid.my-company.com
  - name: SIGRID_VERSION
    value: 1.0.20261120
  - name: SIGRID_SOURCES_REGISTRATION_ID
    value: azure-devops-onprem
jobs:
  - job: sigrid_publish
    container: 571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:${{ variables.SIGRID_VERSION }}
    steps:
      - checkout: self
      - script: run-analyzers --publish
        env:
          # Secret variables must be mapped explicitly
          SIGRID_CI_TOKEN: $(SIGRID_CI_TOKEN)
          # Azure DevOps posts the comment with the built-in access token, instead of CICD_COMMENT_TOKEN
          SYSTEM_ACCESSTOKEN: $(System.AccessToken)
```
{% endraw %}

## Example pipeline for Azure DevOps Server

Azure DevOps Server needs a self-hosted agent pool, and no `SIGRID_SOURCES_REGISTRATION_ID`, because it has no OAuth registration in the Helm chart. Set `CICD_CA_CERT` if the server uses a private CA:

{% raw %}
```yaml
trigger: none
pr:
  branches:
    include:
      - main
pool:
  name: my-self-hosted-pool  # an agent with Docker
variables:
  # Secrets: SIGRID_CI_TOKEN is a secret variable, here from a variable group. Never put its value in this file.
  - group: sigrid
  - name: CUSTOMER
    value: company_name
  - name: SYSTEM
    value: $(Build.Repository.Name)
  - name: SIGRID_URL
    value: https://sigrid.my-company.com
  - name: SIGRID_VERSION
    value: 1.0.20261120
  - name: CICD_CA_CERT
    value: /path/to/internal-ca.pem  # only if Azure DevOps Server uses a private CA
jobs:
  - job: sigrid_publish
    container: 571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:${{ variables.SIGRID_VERSION }}
    steps:
      - checkout: self
      - script: run-analyzers --publish
        env:
          # Secret variables must be mapped explicitly
          SIGRID_CI_TOKEN: $(SIGRID_CI_TOKEN)
          # Azure DevOps posts the comment with the built-in access token, instead of CICD_COMMENT_TOKEN
          SYSTEM_ACCESSTOKEN: $(System.AccessToken)
```
{% endraw %}

The image tag uses {% raw %}`${{ variables.SIGRID_VERSION }}`{% endraw %}, which Azure Pipelines resolves when it compiles the pipeline. `$(...)` macro variables are not reliably expanded in the container image. This only works for variables defined in the pipeline file, not in a variable group.

These examples do not contain all variables you may need. For example, add `SIGRID_CA_CERT` if Sigrid uses a private CA. See [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables) for the full list. Sigrid-Multi-Analyzer converts `SYSTEM` to a valid system name, for example lowercase, and uses the original value as display name. Replace the image name if you use a copy of the image in your own registry.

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
