# Sigrid on-premise: Analysis with Gerrit and Jenkins

This documentation covers on-premise Sigrid. It is not applicable for cloud-based Sigrid.
{: .attention }

This page shows how to run Sigrid-Multi-Analyzer in a Jenkins job for Gerrit, and how to receive Sigrid's feedback in Gerrit changes. It builds on the general [analysis configuration](onpremise-analysis.md), which describes the environment variables and certificates.

## Source code in Sigrid

Sigrid shows an *Open in external VCS* (version control system) button, which opens the file in Gerrit, instead of showing the file itself, see [source code links](onpremise-kubernetes.md#source-code-links-for-azure-devops-server-and-gerrit). This needs the [Gitiles plugin](https://gerrit.googlesource.com/gitiles/) in Gerrit, which shows source code in Gerrit. No OAuth registration is needed, so you don't need to set `SIGRID_SOURCES_REGISTRATION_ID` in your CI job.

## Storing variables

Gerrit has no CI pipelines of its own, so the analysis runs in a Jenkins job. Sigrid-Multi-Analyzer reads its settings from environment variables, and a Jenkins job gets those from several places:

| Source | Where to configure it | Use it for |
|---|---|---|
| Credentials | The *Credentials* of the job's folder, or consider *Manage Jenkins → Credentials* to share them with all jobs. | Secrets: `SIGRID_CI_TOKEN` as *Secret text*, the Gerrit account (`GERRIT_USER` and `GERRIT_PASSWORD`) as *Username with password*. |
| `environment` block | The `Jenkinsfile` of the job. | Values that are not secret, such as `CUSTOMER`, `SYSTEM` and `SIGRID_URL`, and for mapping credentials to variables. |
| Global properties | *Manage Jenkins → System → Global properties → Environment variables*. Available in all jobs. | Optional: values that are not secret and the same for all jobs, so you don't repeat them in every `Jenkinsfile`. |
| Gerrit plugin | Set by the plugin when it starts the job, or written in the `environment` block [without the plugin](#without-the-gerrit-plugin). | The change details: `GERRIT_PROJECT`, `GERRIT_BRANCH`, `GERRIT_CHANGE_ID`, `GERRIT_REFSPEC`. |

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
| `GERRIT_USER` | The Gerrit user that posts the comment, for example a user per person or per team. You can also use it to clone the repository. It needs read access to the repositories; it doesn't vote on labels, so it needs no label permissions. |
| `GERRIT_PASSWORD` | The HTTP password of `GERRIT_USER`, generated in Gerrit under *Settings → HTTP Credentials* and stored as a Jenkins credential. Token-based authentication is not supported. |
| `CICD_CA_CERT` | The CA certificate for posting the comment, only if Gerrit uses a private CA. Falls back to `SIGRID_CA_CERT`. |

## Example pipeline

This example uses the [Gerrit Trigger](https://plugins.jenkins.io/gerrit-trigger) plugin: configure it under *Build Triggers* in the job, so it starts the job for every new patch set and sets the `GERRIT_*` variables. Add this `Jenkinsfile` to the repository. It runs Sigrid-Multi-Analyzer as a pod on Kubernetes:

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
        memory: 8Gi
      limits:
        memory: 8Gi
'''
      defaultContainer 'sigrid-multi-analyzer'
    }
  }
  options {
    skipDefaultCheckout()  // the Analyze stage checks out the change itself
  }
  environment {
    CUSTOMER = 'company_name'
    SYSTEM = 'my-project'
    SIGRID_URL = 'https://sigrid.my-company.com'
    GERRIT_BASE_URL = 'https://gerrit.my-company.com'
    GERRIT_REPO = "${env.GERRIT_PROJECT}"  // GERRIT_* change details come from the Gerrit plugin
    // SIGRID_CI_TOKEN and GERRIT_PASSWORD are Jenkins credentials. Never put their values in this file.
    SIGRID_CI_TOKEN = credentials('SIGRID_CI_TOKEN')
  }
  stages {
    stage('Analyze') {
      steps {
        sh 'git clone "$GERRIT_BASE_URL/$GERRIT_REPO.git" .'
        // A clone only contains branches; fetch the patch set of the change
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

This example does not contain all variables you may need, see [environment variables](onpremise-analysis.md#sigrid-multi-analyzer-environment-variables). If Sigrid or Gerrit uses a private CA, mount the CA certificate in the pod and set `SIGRID_CA_CERT`, `GIT_SSL_CAINFO` (for cloning) and, if Gerrit uses a different CA than Sigrid, `CICD_CA_CERT` (for feedback). Replace the container image name if you use your own container registry.

## Without the Gerrit plugin

Without a Gerrit plugin, write the change details in the `environment` block yourself. This is useful to test the setup on one change. Use the `Jenkinsfile` above, with this `environment` block and `Analyze` stage:

{% raw %}
```groovy
  environment {
    CUSTOMER = 'company_name'
    SYSTEM = 'my-project'
    SIGRID_URL = 'https://sigrid.my-company.com'
    GERRIT_BASE_URL = 'https://gerrit.my-company.com'
    GERRIT_REPO = 'my-project'
    GERRIT_BRANCH = 'main'
    GERRIT_CHANGE_ID = 'I444ad0a3d6d96e5f8bd969fa598f43ba3082887d'  // from the commit message of the change
    // SIGRID_CI_TOKEN and GERRIT_PASSWORD are Jenkins credentials. Never put their values in this file.
    SIGRID_CI_TOKEN = credentials('SIGRID_CI_TOKEN')
  }
  stages {
    stage('Analyze') {
      steps {
        sh 'git clone "$GERRIT_BASE_URL/$GERRIT_REPO.git" .'
        withCredentials([usernamePassword(credentialsId: 'gerrit-sigrid', usernameVariable: 'GERRIT_USER', passwordVariable: 'GERRIT_PASSWORD')]) {
          sh '/usr/local/bin/run-analyzers --publish'
        }
      }
    }
  }
```
{% endraw %}

This analyzes the target branch and posts the feedback on the given change. Because the change is fixed in the file, it only works for that change. To get feedback on every new patch set, use the Gerrit plugin.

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
