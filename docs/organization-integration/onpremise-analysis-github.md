# Sigrid on-premise: Analysis with GitHub Actions

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in GitHub Actions, and how to receive Sigrid's feedback in pull requests. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows source code files from GitHub in the Code Explorer. This needs an OAuth registration in the Helm chart, see [connection to source code repositories](onpremise-kubernetes.md#g-optional-connection-to-source-code-repositories). Set `SIGRID_SOURCES_REGISTRATION_ID` to the ID of that registration, unless it is the only one in the Helm chart. Without the registration, Sigrid shows an *Open in external VCS* button instead.

## Storing variables

Store the secrets `SIGRID_CI_TOKEN` and `CICD_COMMENT_TOKEN` as Actions secrets, in the repository's *Settings → Secrets and variables → Actions*.

If several repositories use Sigrid, consider storing them as organization secrets instead, in the organization's *Settings → Secrets and variables → Actions*, so you manage them in one place. You choose which repositories can use each secret.

GitHub does not pass secrets to the job automatically: the workflow maps them to environment variables with {% raw %}`${{ secrets.NAME }}`{% endraw %}, as in the example below.

Never put the value of a secret, such as `SIGRID_CI_TOKEN` or `CICD_COMMENT_TOKEN`, in the pipeline file: anyone who can read the repository can read it there.

The other variables, such as `CUSTOMER` and `SIGRID_URL`, are not secret. The example sets them in the workflow file. You can also consider storing them as repository or organization *variables* on the same page, and refer to them with {% raw %}`${{ vars.NAME }}`{% endraw %}.

## Pull request feedback

Sigrid posts its feedback as a comment on the pull request, using the following variable:

| Variable | Description |
|---|---|
| `CICD_COMMENT_TOKEN` | GitHub fine-grained token with *Issues* and *Pull requests* set to *Read and write*, or a classic token with the `repo` scope. |

To create the token:

- In GitHub, go to *Settings → Developer settings → Personal access tokens*, preferably of a service account.
- Create a fine-grained token for the target repositories with *Issues* and *Pull requests* set to *Read and write*, or a classic token with the `repo` scope. Sigrid posts the comment through GitHub's issue comments API, which pull requests share with issues.
- Store it as the `CICD_COMMENT_TOKEN` secret, see [storing variables](#storing-variables).

Sigrid detects pull request workflows through the `GITHUB_EVENT_NAME` variable, and uses `GITHUB_API_URL` as the API endpoint, so this works for both github.com and GitHub Enterprise Server. `GITHUB_EVENT_NAME` is only `pull_request` when a pull request triggers the workflow, so the workflow needs `on: [pull_request]`, as in the example below.

## Example pipeline

Add this workflow to the repository, for example as `.github/workflows/sigrid.yml`:

{% raw %}
```yaml
name: Sigrid
on: [pull_request]
jobs:
  sigrid-publish:
    runs-on: ubuntu-latest
    container:
      image: 571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:1.0.20261120
    env:
      CUSTOMER: company_name
      SYSTEM: ${{ github.event.repository.name }}
      SIGRID_URL: https://sigrid.my-company.com
      SIGRID_SOURCES_REGISTRATION_ID: github-onprem
      # Secrets: repository or organization secrets, mapped explicitly. Never put their values in this file.
      SIGRID_CI_TOKEN: ${{ secrets.SIGRID_CI_TOKEN }}
      CICD_COMMENT_TOKEN: ${{ secrets.CICD_COMMENT_TOKEN }}
    steps:
      - uses: actions/checkout@v4
      - run: run-analyzers --publish
```
{% endraw %}

This example does not contain all variables you may need. For example, add `SIGRID_CA_CERT` and `CICD_CA_CERT` if Sigrid or GitHub Enterprise Server uses a private CA. See [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables) for the full list. Sigrid-Multi-Analyzer converts `SYSTEM` to a valid system name, for example lowercase, and uses the original value as display name. Replace the image name if you use a copy of the image in your own registry, and use a self-hosted runner if GitHub-hosted runners cannot reach Sigrid.

## Sharing the pipeline with other teams

Instead of copying the workflow into every repository, publish it once as a [reusable workflow](https://docs.github.com/en/actions/sharing-automations/reusing-workflows), for example in a repository `my-org/sigrid-workflows`. Add `on: workflow_call` to the workflow above, and let teams call it:

{% raw %}
```yaml
name: Sigrid
on: [pull_request]
jobs:
  sigrid:
    uses: my-org/sigrid-workflows/.github/workflows/sigrid.yml@v1
    secrets: inherit
```
{% endraw %}

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
