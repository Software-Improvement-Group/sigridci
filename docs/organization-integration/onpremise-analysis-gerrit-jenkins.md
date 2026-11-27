# Sigrid on-premise: Analysis with Gerrit and Jenkins

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in a Jenkins job for Gerrit, and how to receive Sigrid's feedback in Gerrit changes. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows an *Open in external VCS* button, which opens the file in Gerrit's Gitiles plugin, instead of showing the file itself, see [source code links](onpremise-kubernetes.md#source-code-links-for-azure-devops-server-and-gerrit). No OAuth registration is needed, so you don't need `SIGRID_SOURCES_REGISTRATION_ID`.

## Storing variables

Gerrit has no CI pipelines of its own, so the analysis runs in a Jenkins job. Sigrid-Multi-Analyzer reads its settings from environment variables, and a Jenkins job gets those from several places:

| Source | Where to configure it | Use it for |
|---|---|---|
| Credentials | The *Credentials* of the job's folder, or consider *Manage Jenkins → Credentials* to share them with all jobs. | Secrets: `SIGRID_CI_TOKEN` as *Secret text*, the Gerrit account (`GERRIT_USER` and `GERRIT_PASSWORD`) as *Username with password*. |
| `environment` block | The `Jenkinsfile` of the job. | Values that are not secret, such as `CUSTOMER`, `SYSTEM` and `SIGRID_URL`, and for mapping credentials to variables. |
| Global properties | *Manage Jenkins → System → Global properties → Environment variables*. Available in all jobs. | Optional: values that are not secret and the same for all jobs, so you don't repeat them in every `Jenkinsfile`. |
| Gerrit plugin | Set by the plugin when it starts the job. | The change details: `GERRIT_PROJECT`, `GERRIT_BRANCH`, `GERRIT_CHANGE_ID`, `GERRIT_REFSPEC`. |

A credential is not an environment variable by itself. The `Jenkinsfile` maps it to one, either with `credentials('id')` in the `environment` block or with a `withCredentials` step, as in the example below. Jenkins masks these values in the build log. To see which variables a job gets, add a step `sh 'env | sort'` to a test build.

Never put the value of a secret, such as `SIGRID_CI_TOKEN` or `GERRIT_PASSWORD`, in the `Jenkinsfile`: anyone who can read the repository can read it there.

Use a Jenkins plugin for Gerrit, such as [Gerrit Trigger](https://plugins.jenkins.io/gerrit-trigger), to start the job for every new patch set. You configure the trigger in the job configuration, under *Build Triggers*. Variable names can differ per plugin and version, so check the `env` output.

## Change feedback

Sigrid posts its feedback as a comment on the Gerrit change, using the following variables instead of `CICD_COMMENT_TOKEN`:

| Variable | Description |
|---|---|
| `GERRIT_BASE_URL` | The base URL of your Gerrit server, starting with `https://`. Setting it makes Sigrid-Multi-Analyzer treat the job as a Gerrit pipeline. |
| `GERRIT_REPO` | The repository name as used within Gerrit. The Gerrit Trigger plugin provides it as `GERRIT_PROJECT`. |
| `GERRIT_BRANCH` | The target branch of the change. Provided by the Gerrit plugin. |
| `GERRIT_CHANGE_ID` | The Change-Id of the change, starting with `I`. Provided by the Gerrit plugin. Without it, no comment is posted. |
| `GERRIT_USER` | A dedicated Gerrit service account that posts the comment. Don't use an administrator account. |
| `GERRIT_PASSWORD` | The HTTP password of that account, stored as a Jenkins credential. Token-based authentication is not supported. |
| `SIGRID_GERRIT_CA_CERT_PATH` | The CA certificate for posting the comment, only if Gerrit uses a private CA. |

The service account needs read access to the repositories. It posts the comment without voting on labels, so it needs no label permissions. Generate its HTTP password in Gerrit under *Settings → HTTP Credentials*.

## Example pipeline

Add this `Jenkinsfile` to the repository. It runs Sigrid-Multi-Analyzer as a pod on Kubernetes, with a CA certificate from a ConfigMap:

{% raw %}
```groovy
pipeline {
  agent {
    kubernetes {
      yaml '''
apiVersion: v1
kind: Pod
spec:
  containers:
  - name: sigrid-multi-analyzer
    image: 571600876202.dkr.ecr.eu-central-1.amazonaws.com/softwareimprovementgroup/sigrid-multi-analyzer:1.0.20261120
    command: ["sleep"]
    args: ["infinity"]
    resources:
      requests:
        cpu: "1"
        memory: 8Gi
      limits:
        memory: 8Gi
    volumeMounts:
    - name: custom-cert
      mountPath: /etc/custom-certs
      readOnly: true
  volumes:
  - name: custom-cert
    configMap:
      name: my-ca-bundle
'''
      defaultContainer 'sigrid-multi-analyzer'
    }
  }
  options {
    // The job clones the change itself, see the Analyze stage
    skipDefaultCheckout()
  }
  environment {
    CUSTOMER = 'company_name'
    SYSTEM = 'my-project'
    SIGRID_URL = 'https://sigrid.my-company.com'
    GERRIT_BASE_URL = 'https://gerrit.my-company.com'
    // GERRIT_PROJECT, GERRIT_BRANCH, GERRIT_CHANGE_ID and GERRIT_REFSPEC come from the Gerrit plugin.
    GERRIT_REPO = "${env.GERRIT_PROJECT}"
    // Secrets: Jenkins credentials. Never put their values in this file.
    // GERRIT_USER and GERRIT_PASSWORD are mapped with withCredentials below.
    SIGRID_CI_TOKEN = credentials('SIGRID_CI_TOKEN')
    SIGRID_CA_CERT = '/etc/custom-certs/root-ca.pem'
    GIT_SSL_CAINFO = '/etc/custom-certs/root-ca.pem'
    SIGRID_GERRIT_CA_CERT_PATH = '/etc/custom-certs/root-ca.pem'
  }
  stages {
    stage('Analyze') {
      steps {
        sh 'git clone "$GERRIT_BASE_URL/$GERRIT_REPO.git" .'
        sh 'git fetch origin "$GERRIT_REFSPEC" && git checkout FETCH_HEAD'
        withCredentials([usernamePassword(credentialsId: 'gerrit-sigrid', usernameVariable: 'GERRIT_USER', passwordVariable: 'GERRIT_PASSWORD')]) {
          sh '/usr/local/bin/run-analyzers --publish'
        }
      }
    }
  }
}
```
{% endraw %}

The job checks out the patch set of the change (`GERRIT_REFSPEC`), so the feedback is about the change, not about the target branch. `skipDefaultCheckout()` stops Jenkins from checking out the repository first, which would make the `git clone` fail. Sigrid-Multi-Analyzer analyzes the job's workspace (`WORKSPACE`). `GIT_SSL_CAINFO` is only for cloning from Gerrit with a private CA.

This example does not contain all variables you may need. Leave out the three certificate variables and the ConfigMap if Sigrid and Gerrit use public certificates. See [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables) for the full list. Replace the image tag with the Sigrid version of your deployment, and the image name if you use a copy of the image in your own registry. A Docker agent works as well, as long as it runs the Sigrid-Multi-Analyzer image. For the Gerrit side, such as the Gitiles plugin, see [Sigrid CI for Gerrit](../sigridci-integration/gerrit.md).

## Sharing the pipeline with other teams

Instead of copying the `Jenkinsfile` into every repository, put the pipeline in a [shared library](https://www.jenkins.io/doc/book/pipeline/shared-libraries/), for example as `vars/sigridAnalysis.groovy`, and register it in *Manage Jenkins → System → Global Trusted Pipeline Libraries*. Teams then only need:

{% raw %}
```groovy
@Library('sigrid') _
sigridAnalysis(system: 'my-project')
```
{% endraw %}

This also keeps the image tag in one place, so you only update it there when you upgrade Sigrid.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
