Sigrid release notes
====================

SIG uses [continuous delivery](https://en.wikipedia.org/wiki/Continuous_delivery), meaning that every change to Sigrid or the underlying analysis is released once our development pipeline has completed. On average, we release somewhere between 10 and 20 times per day. This page therefore doesn't list every single change, since that would quickly lead to an excessively long list of small changes. Instead, this page lists Sigrid and analysis changes that we consider noteworthy for the typical Sigrid user.

### December 14, 2026

- **Sigrid Axis:** The Guardrails quality gate can now run with the [Axis CLI](https://www.npmjs.com/package/@softwareimprovementgroup/axis-cli), which is now the recommended way. It is faster and more token efficient than the MCP tool, which remains available. See [run the quality gate with the Axis CLI](../axis/guardrails.md#run-the-quality-gate-with-the-axis-cli).
- **Sigrid API:** The API has been extended for the recently-released system groups. You can now [manage system group permissions](../integrations/sigrid-api-documentation.md#managing-system-group-permissions) using the API.
- **Sigrid API:** Not specifically related to system groups, but we have extended the API with [an end point to obtain your access rights for a system](../integrations/sigrid-api-documentation.md#retrieving-your-capabilities-on-a-system). 
- **Integrations:** We now provide [migration scripts for migrating to system groups](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/user-management). This migration is not a one-size-fits-all, so we intentionally released these migration scripts as open source, so that you can change them based on your specific needs.

### November 30, 2026

- **System groups:** Access management in Sigrid has moved to system groups. System groups let you organize your systems into a hierarchy that suits you, for example by division and team, or by functional area. Access is managed on these groups and cascades down to the systems and groups below them, which makes access management easier and more consistent. Existing users, roles and systems are migrated by SIG, and current access permissions are retained. See [System groups](../organization-integration/system-groups.md) and [Migrating to system groups](../organization-integration/system-groups-migration.md).
- **User roles:** User roles have been renamed, but their permissions remain largely the same. A new Viewer role has been introduced, with read-only access: Viewers can see everything a Contributor can see, but cannot make changes such as editing findings. No users are automatically migrated to this role, you can assign it manually. For more details about the roles and their permissions, see [roles and access](../organization-integration/system-groups-access.md).

### November 16, 2026

- **Sigrid Axis:** The Axis portfolio view has been redesigned. A new Dashboard tab gives you one overview of AI adoption, speed, and output quality across your portfolio. The other tabs are now called AI Adoption, Speed, and Output Quality, and all modules now share the same look and feel.
- **AI Code Governance:** The percentage of AI-generated code is now based only on the code that Sigrid could classify, instead of all code. This gives a more accurate picture of AI adoption.
- **Technology support:** Dependency detection for Rust has been improved.

### November 2, 2026

- **Sigrid CI:** Sigrid CI now supports integration with [Gerrit](https://www.gerritcodereview.com). The [Sigrid CI documentation](../sigridci-integration/gerrit.md) contains instructions on how to set this up.
- **IDE integrations:** Architecture findings are now available in the Sigrid IDE integrations for JetBrains and Visual Studio Code. 
- **AI Code Governance:** AI generated code detection now also covers C++, Kotlin, PHP, Swift, TypeScript, and Vue, in addition to Java, Python, and C#. This gives you insight into AI coding adoption across more of your portfolio. See the [technology support documentation](technology-support.md#list-of-supported-technologies) for the full list.
- **Sigrid Axis:** The Guardrails quality gate now also supports Mendix microflows and nanoflows, Dart, X++, and Navision, so agents working in these technologies get the same feedback before they report a task done. Dart, X++, and Navision are checked for maintainability only. See [Guardrails](../axis/guardrails.md#supported-technologies) for details.

### October 19, 2026

- **Sigrid CI:** Sigrid CI now includes architecture feedback! The focus is on feedback that is simple, practical, and uncontroversial. Find out more in [the Sigrid CI documentation](../sigridci-integration/using-sigridci.md).
- **Sigrid CI:** Sigrid CI has been redesigned. Now that Sigrid is adding more and more feedback, the focus should be helpful guidance how to improve, not flood you with lists of things to do. Especially now that there are more reviews than ever due to AI.
- **Sigrid Axis:** Sigrid Axis is now available for on-premise Sigrid. The Axis frontend runs as an optional Helm component, and a cronjob aggregates the metrics shown in Axis. See [Sigrid Axis for Sigrid On-Premise](../organization-integration/onpremise-axis.md) for how to enable it.
- **Sigrid API:** The [end point to retrieve the architecture graph](../integrations/sigrid-api-documentation.md#architecture-quality-data) now allows you to select a date. Previously, this end point could only be used to retrieve the current state.

### October 5, 2026

- **Rules management:** Administrators can now exclude a noisy security rule for the entire portfolio, directly from a finding, and review all excluded rules on the new Rules Management page. This saves every team from dealing with the same false positives separately. See [Rules management](../capabilities/portfolio-rules-management.md).
- **Technology support:** Sigrid now also supports security analysis [Erlang](https://www.erlang.org), on top of the support for maintainability and architecture that was added last month.

### October 1, 2026

- **Sigrid Axis:** Sigrid's integration for AI coding agents is now [Sigrid Axis](../axis/README.md). It has two capabilities: Guardrails, which keeps an agent from introducing new security and maintainability problems, and Auto-fix Agents, which plans and fixes the problems Sigrid already found. The Claude Code plugin is now `axis@sigrid`, the MCP server is the Sigrid Axis MCP server, the skills have new names, and the Sigrid profile now lives in each repository. If you used the Sigrid AI Toolkit, see [upgrade from the Sigrid AI Toolkit](../axis/installation.md#upgrade-from-the-sigrid-ai-toolkit) for what to change.

### September 28, 2026

- **Security:** We update Sigrid's security ruleset more frequently, since new security threats are emerging faster than ever. We're extending our infrastructure configuration checks. This will not result in critical findings, but you might see some new non-critical finings emerge within your portfolio.
- **Sigrid CI:** The upload size checks are now more strict. If your upload exceeds the maximum size, or your upload is empty, or your upload is so small it's no longer plausible (i.e. less than 200 bytes), Sigrid CI will fail. This helps to catch broken pipelines or Sigrid CI configurations.

### September 21, 2026

- **Technology support:** Sigrid now supports [pylock.toml for Python projects](https://packaging.python.org/en/latest/specifications/pylock-toml/) in Open Source Health.
- **Security:** Improving our ruleset is not just adding more and more rules. It's also about *removing* rules that are no longer relevant, or that are seen as low-value by users. We have removed 70 rules that were frequently reported as low-value.
- **On-premise:** The [Sigrid MCP integration](../axis/installation.md) is now part of on-premise Sigrid. See [Sigrid MCP server for Sigrid On-Premise](../organization-integration/onpremise-mcp.md) for how to enable it.
- **Integrations:** The integrations for exporting Sigrid's architecture data have been updated so that you can [export a list of all dependencies in a system to CSV](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/architecture-export). This is useful for when you need to manually post-process this data, or if you need it for a use case outside of Sigrid. If you want to integrate Sigrid's architecture data with other systems on a regular basis, we recommend [using the API](../integrations/sigrid-api-documentation.md#architecture-quality-data) instead of a CSV.

### September 7, 2026

- **Sigrid CI:** After a successful Beta phase, Sigrid CI security feedback is now generally available. If your Sigrid license includes Sigrid Security, you will automatically receive security feedback from Sigrid CI. The [Sigrid CI documentation](../sigridci-integration/using-sigridci.md#security-feedback) contains more information on this feedback. If you do *not* want security feedback, you can disable it in [the Sigrid CI configuration](../reference/client-script-usage.md#command-line-options).
- **Technology support:** Sigrid now supports the [Clojure](https://clojure.org) programming language.
- **Technology support:** Sigrid's support for SQL technologies has been simplified and improved. Previously, different SQL dialects like PL/SQL (Oracle), T-SQL (Microsoft), and PostgreSQL (Postgres) had different support levels. This has been homogenized so that every SQL dialect now supports the same features. In practical terms, this means you might see new dependencies that Sigrid was previously unable to find.
- **Security:** Now that attackers are using AI to discover new vulnerabilities, new security threats are emerging faster than ever. Starting from today, you may see new findings related to one of the following: cryptographic algorithms, deserialization, cookie security, hard-coded credentials, password hashing, and password storage.

### August 24, 2026

- **Report Generator:** Generate PowerPoint reports directly from the Portfolio or System Overview, to facilitate and integrate with offline reporting flows. [Find out more](../capabilities/generated-reports.md).
- **Technology support:** Sigrid now supports the [Erlang](https://www.erlang.org) programming language for maintainability analysis. Additional support for architecture insights will be added in the coming weeks.
- **On-premise:** Sigrid now supports Azure DevOps repository names with spaces or other non-alphanumerical characters. This makes it easier to reuse your repository name as a system name in Sigrid, without manually needing to configure the system name for each repository.

### August 10, 2026

- **Mendix QSM:** Sigrid now supports integration with [Mendix Pipelines](https://docs.mendix.com/developerportal/deploy/mendix-pipelines/). This allows you to automatically publish your app to Sigrid, as part of your time. [The documentation](../sigridci-integration/mendix-pipelines.md) contains more information on how you can configure this integration in Mendix Pipelines.
- **Sigrid CI:** Sigrid CI will now also provide feedback on the Component Independence system property. This is the start of expanding architecture feedback throughout the Sigrid platform.
- **Open Source Health:** Sigrid now fully supports Python's [pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
- **Open Source Health:** Support for Mendix [RequiredLib libraries](https://docs.mendix.com/appstore/creating-content/best-practices/development/#dependencies) has been improved. Previously, all occurrences of a RequiredLib were reported separately. This has been improved so that all occurrences of a RequiredLib are now combined into a single entry. This makes the libraries table easier to read, and it also allows you to easily see where each RequiredLib is used.

### July 27, 2026

- **Configuration:** Previously, the Sigrid configuration required you to list all technologies in your Sigrid configuration. This had two downsides: The first is that it's cumbersome. The second is more serious: If the technologies in your system *change* over time, and you forget to update the Sigrid configuration accordingly, it means that Sigrid will not monitor the new technology. To make this more convenient and less error prone, Sigrid is now able to automatically detect the technologies in your system. This behavior is now the default for new systems. *Existing* systems and configurations are unaffected and will continue to work. Moreover, it remains possible to override the automatic detection and list the technologies manually. The [documentation for the scope configuration file](../reference/analysis-scope-configuration.md#defining-technologies) has been updated to describe both options.
- **Sigrid API:** You can now retrieve architecture quality ratings for a certain time period, instead of just being able to retrieve the current state. You can use this trend information for reporting purposes. The [REST API documentation](../integrations/sigrid-api-documentation.md#architecture-quality-ratings) has been updated with instructions on how to use this option.
- **On-premise:** The [AI code detection and dashboards](../capabilities/system-ai-governance.md) are now also available in on-premise Sigrid. Note that you may need an additional license in order to enable this functionality.
- **IDE integrations:** The Sigrid integrations for [Visual Studio Code](../integrations/vscode-extension.md) and [JetBrains](../integrations/jetbrains-extension.md) are now able to create issues in Azure DevOps. This functionality was already available for JIRA, but is now also available for the Azure DevOps issue tracker.
- **Integrations:** We added a script that helps you to export a SBOM for a part of your portfolio, e.g. for certain teams or divisions. You can find this script [on GitHub](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/export-portfolio-dependencies#export-portfolio-dependencies-to-sbom).

### July 13, 2026

- **Configuration:** Sigrid administrators can now configure a custom support email address for their organization, via the "Metadata" option in the "Portfolio Settings" menu. This address is then shown to your users when they need help, instead of the default SIG support address. See the [organization metadata documentation](../organization-integration/metadata.md#organization-level-metadata) for details.
- **On-premise:** The documentation and academy links shown in the Sigrid user interface can now be configured per deployment, so they can point to a mirrored documentation site or be hidden entirely in air-gapped environments. See the [on-premise release notes](../organization-integration/onpremise-release-notes.md) for details.
- **IDE integrations:** The Sigrid extension for JetBrains IDEs is now available from [the JetBrains Marketplace](https://plugins.jetbrains.com/plugin/32479-sigrid). You can find more information on how to use the IDE extension in [the documentation](../integrations/jetbrains-extension.md).
- **Sigrid CI:** By default, Sigrid CI will only point out the top issues in its feedback, to avoid overwhelming people with huge lists of findings. But some people *do* want to see all findings. We have added [an option to configure how detailed Sigrid CI feedback should be](client-script-usage.md#command-line-options). If you add `--detaillevel full`, Sigrid CI will point out every single finding in its feedback.
- **Architecture Quality:** Previously, the Knowledge Awareness metric would always assume a full year of Git history. If the Git history was less than a year, either because the project exists for less than a year or because you are not publishing all history to Sigrid, it would assume the missing period as "no knowledge". This is not a fair reflection of the situation, so it has been corrected to only analyze the available Git history, treating the missing period as simply unavailable.

### June 29, 2026

- **Code Explorer:** The user interface within the Code Explorer has been expanded to be more flexible. You can now choose to collapse the source code, giving you more space to browse the list of findings. The [Code Explorer documentation](../capabilities/system-code-explorer.md) has been updated accordingly. 
- **Sigrid CI:** Pull request feedback comments can now be posted directly using the built-in `GITHUB_TOKEN`, making the `mshick/add-pr-comment` action optional. No additional configuration is required.
- **On-premise:** The Sigrid Multi-Analyzer now fails early when a system has been deactivated in the Sigrid system settings page.
- **On-premise:** Fixed custom CA certificates not being passed through when posting PR/MR feedback comments. See the [On-premise release notes](../organization-integration/onpremise-release-notes.md) for details.
- **On-premise:** The Sigrid Multi-Analyzer now validates your Sigrid credentials and configuration before starting an analysis, so pipeline jobs fail fast with a clear message when the `SIGRID_CI_TOKEN` is missing, invalid, or lacks access to the system. Systems that have not been on-boarded yet are now reported clearly instead of failing with a confusing error. See the [On-premise release notes](../organization-integration/onpremise-release-notes.md) for details.
- **Technology support:** Sigrid now properly counts test code for Rust. Previously, certain types of test code were not picked up and did therefore not count towards the test code ratio in Sigrid. If you're using Rust in Sigrid, do not forget to [configure your upload](technology-support.md#technology-conversion-configuration) accordingly.
- **Technology support:** Sigrid's Open Source Health now detects dependencies and versions for [Hex](https://hex.pm), which is commonly used with the [Erlang](https://www.erlang.org) and [Elixir](https://elixir-lang.org) programming languages. Initial support is basic, as can be seen in the [technology support list](technology-support.md#supported-open-source-ecosystems), but will be expanded in the coming months.
- **Integrations:** An open source [integration for posting new Sigrid security findings](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/teams-security-findings) to Microsoft Teams is now available. A similar integration already existed for Slack, but is now also ailable to organizations using Microsoft Teams.

### June 15, 2026

- **IDE integrations:** The Sigrid extension for [Visual Studio Code](https://github.com/Software-Improvement-Group/sigrid-vscode-extension) now allows you to export Sigrid findings to [JIRA](https://www.atlassian.com/software/jira). You can use this in a process where you first triage Sigrid findings in your IDE, then mark certain findings as "will fix", then automatically create a JIRA issue based on those findings.
- **IDE integrations:** A beta version of the [Sigrid extension for JetBrains IDEs](https://github.com/Software-Improvement-Group/sigrid-jetbrains-plugin) is now available. It offers similar functionality as the Sigrid IDE integrations for Visual Studio Code and Mendix Studio Pro. Instructions and downloads for the beta version are available from GitHub. 
- **On-premise:** The support page in the Sigrid UI now shows the Sigrid version number for on-premise deployments, instead of only a commit SHA. See the [On-premise release notes](../organization-integration/onpremise-release-notes.md) for details.

### June 1, 2026

- **On-premise:** Fixed analyzer configuration to respect `sigrid.yaml` enabled/disabled flags. DependencyChecker now properly receives scope settings.

### May 18, 2026

- **On-premise:** Fixed console errors caused by missing Matomo analytics stub in on-premises deployments. See [On-premise release notes](../organization-integration/onpremise-release-notes.md) for details.
- **AI Code Governance:** See where AI-generated code and AI technologies live, from portfolio level down to each system, directly in Sigrid. You can find more information in the [AI Code Governance documentation](../capabilities/system-ai-governance.md).
- **On-premise:** The LDAP group sync integration now removes Sigrid users that are no longer present in LDAP by default. You can find more information in the [on-premise documentation](../organization-integration/onpremise-ldap-group-sync.md).

### May 1, 2026

- The SIG model update 2026 is now live! Each year, SIG updates its quality models to reflect evolving industry trends and best practices. These updates are based on insights from the 30,000 systems in the SIG benchmark, helping ensure that our models remain current and relevant. You can read more in the [announcement](../reference/quality-model-documents/2026-model-changes.md).
- **Technology support:** Sigrid now supports [PNPM](https://pnpm.io) for Open Source Health, including support for [version catalogs](https://pnpm.io/catalogs) and [lock files](https://pnpm.io/git).

### April 20, 2026

- As we do every year, SIG will update its quality models based on industry trends. This year, we are communicating key changes *before* the new model is introduced. We have added [an overview of key changes in the 2026 model](../reference/quality-model-documents/2026-model-changes.md), and we have already updated [the quality model documentation](../reference/sig-quality-models.md). Having information in advance might be helpful to understand and prepare for these changes, and makes sure there are no surprised when the new models are introduced.
- **Open Source Health:** Sigrid now includes a new [library management overview page](../capabilities/portfolio-library-management.md). This dashboard allows you to quickly identify where in your portfolio a certain open source library is used, and which versions are being used where.
- **Management dashboard:** The management dashboard used the concepts of technical debt and maintenance effort ambiguously, and in some cases incorrectly. This has been corrected so that the management dashboard now clearly displays maintenance effort insights. Wherever the maintenance effort has a relevant correlation to technical debt, explanations have been clarified as well.
- **Open Source Health:** You are now able to exclude freshness risk and management risk for open source libraries [in your configuration](../reference/analysis-scope-configuration.md#exclude-open-source-health-risks). This means that every type of open source issue is now customizable, which is helpful to avoid Sigrid reporting unfixable issues over and over again.
- **Technology support:** Added support for the NavaScript programming language.
- **Mendix QSM:** The QSM extension for Mendix Studio Pro is now available from [Mendix Marketplace](https://marketplace.mendix.com/link/component/260132). More information on using this extension is available from its [documentation](../integrations/mendix-studio-pro-extension.md).

### April 7, 2026

- **Portfolio overview:** The new portfolio overview dashboard has different tabs for different use cases:
  - Prioritize which systems require your attention.
  - Track objectives, grouped by team or policy.
  - View your landscape's current state, which is the "classic" dashboard you're used to, and which is still around.
- **Sigrid CI:** Sigrid CI feedback for Security is now in beta. This allows you to get feedback on security findings during your code review process, allowing you to triage or address these findings before they are merged. You can find out more in the [Sigrid CI documentation](../sigridci-integration/using-sigridci.md). This includes instructions for [adding security feedback to your existing Sigrid CI configuration](../sigridci-integration/using-sigridci.md#adding-security-feedback-to-an-existing-sigrid-ci-configuration).
- **IDE extensions:** Initial documentation is now available for the Sigrid IDE extensions for [Visual Studio Code](../integrations/vscode-extension.md) and [Mendix Studio Pro](../integrations/mendix-studio-pro-extension.md). Both extensions are currently in Beta, with the first release expected in April.
- **Technology support:** The analyses for HTML, Angular Templates, and Django Templates have all been merged into a single `html` analysis. Sigrid will now automatically figure out which dialect of HTML you're using, without needing to configure this manually. This makes the configuration a bit simpler and easier to manage. As usual, this change is backward compatible, so existing configurations will continue to work.

### March 23, 2026

- **IDE integrations:** Beta versions of the Sigrid IDE integrations for [Mendix Studio Pro](https://github.com/Software-Improvement-Group/sigrid-mendix-studio-pro) and [Visual Studio Code](https://github.com/Software-Improvement-Group/sigrid-vscode-extension) are now available from GitHub. We would love to hear your feedback and ideas! After the beta phase, we will publish the IDE integrations to their respective marketplace.
- **Open Source Health:** Sigrid now supports [Yarn version catalogs](https://yarnpkg.com/features/catalogs). Dependency version information is now extracted from the version catalogs, and shown alongside other dependencies in Sigrid's Open Source Health views. 
- **Sigrid CI:** Sigrid CI can now post feedback as comments for BitBucket pull requests. This feature was already available for the integrations with GitHub, GitLab, and Azure DevOps, but not yet for BitBucket. If you're using BitBucket, you can follow [the instructions for the BitBucket integration](../sigridci-integration/bitbucket-pipelines.md) to set this up.
- **On-premise:** Database initialization for on-premise Sigrid can now also be performed automatically. If you are interested in using this feature, please refer to the [on-premise documentation](../organization-integration/onpremise-automated-database-initialization.md).
- **Integrations:** We have added a number of more [advanced Excel exports](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/excel-exports) to the Sigrid Integrations on GitHub. These Excel exports are intended for (automated) integrations, which is why they are available an integration on GitHub instead of from the Sigrid user interface. One use case how you can use this data is an "hygiene report", which you can use to track various operational tasks (e.g. did all teams enter their metadata). 

### March 9, 2026

- **Sigrid API:** It is now possible to edit a finding's status and/or remark using the API. See the [API documentation](../integrations/sigrid-api-documentation.md#editing-findings) for how to use this new end point.
- **User management:** When someone on-boards a new system into Sigrid, that person is now automatically given access to view that system's results in Sigrid. Previously, these was a separate step, where an administrator had to explicitly give that person access. This led to a common situation where someone was allowed to on-board a system and analyze a system, but was not allowed to actually view the results for that same analysis. Many people found this behavior overly rigid, so it has been changed to a more natural model where the "owner" of the system (i.e. the person who initially on-boarded it) is automatically allowed to view its results.
- **Open Source Health:** Sigrid now supports [CVSS version 4](https://nvd.nist.gov/vuln-metrics/cvss/v4-calculator) to assign severity scores to known vulnerabilities. If a vulnerability publishes both CVSS version 3 and 4 information, Sigrid will prefer CVSS version 4. This change means you might notice some vulnerabilities now receive a different severity score than before.
- **Technology support:** Sigrid is now able to identify [ASP.NET core](https://dotnet.microsoft.com/en-us/apps/aspnet) framework dependencies.
- **Integrations:** We have added an integration to export Sigrid's architecture diagrams in [Graphviz format](https://graphviz.org). You can find this integration as part of the [Sigrid Integrations on GitHub](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/architecture-export).

### February 23, 2026

- **Scope configuration:** If you want to enable Sigrid's [Open Source Health](../capabilities/portfolio-open-source-health.md) or Security capabilities, you previously needed to add some mandatory configuration to the [scope configuration file](../reference/analysis-scope-configuration.md). Many people considered this to be a bit cumbersome, so this has been simplified: Open Source Health and Security will now run automatically, as long as you have the corresponding license. This change is backward compatible, so existing scope configuration files will continue to work.
- **Sigrid CI:** Following the change above, Sigrid CI will now automatically give feedback for Maintainability and/or Open Source Health based on your Sigrid license. If you want, you can still choose to explicitly disable certain feedback in [the Sigrid CI configuration](../sigridci-integration/using-sigridci.md).
- **Sigrid CI:** The Open Source Health feedback in Sigrid CI now understands [sub-systems](client-script-usage.md#using-subsystems-to-combine-repositories). If you're using the sub-systems feature, Sigrid CI will only give feedback on Open Source Health issues within your sub-system. 
- **Sigrid API:** It is now possible to retrieve Sigrid findings in [SARIF format](https://sarifweb.azurewebsites.net) using the API. See the [API documentation](../integrations/sigrid-api-documentation.md#security-and-reliability-findings) for more information.
- **On-premise:** On-premise Sigrid now allows you to automatically synchronize group memberships using LDAP. You can find more information in the [on-premise documentation](../organization-integration/onpremise-ldap-group-sync.md).
- **Technology support:** Sigrid now supports [Visual FoxPro](https://en.wikipedia.org/wiki/Visual_FoxPro). Even though this technology was discontinued in 2007, we do occasionally receive requests from people working on legacy codebases.

### February 13, 2026

- **Security:** We've updated Sigrid's security ruleset. As new security vulnerabilities are regularly discovered, it is essential to proactively adapt our checks to ensure robust and up-to-date protection for your software. With this update, Sigrid will introduce additional security checks designed to detect emerging threats more effectively:
  - `HttpServletRequest.getRequestedSessionId()` should not be used
  - `null` should not be used with `Optional`
  - Collections should not be passed as arguments to their own methods
  - Credentials should not be hard-coded
  - Dissimilar primitive wrappers should not be used with the ternary operator without explicit casting
  - Formatting SQL queries is security-sensitive
  - Loops with at most one iteration should be refactored
  - Passwords should not be stored in plaintext or with a fast hashing algorithm
  - Secure random number generators should not output predictable values
  - Using hardcoded IP addresses is security-sensitive

### February 9, 2026

- **Mendix QSM:** Added support for Mendix design modules. If your Mendix app includes a `themesource` directory, you will now see that directory being analyzed by Sigrid.
- **Open Source Health:** Sigrid only scans for production dependencies, and will ignore your test and development dependencies. Based on this principe, Maven dependencies with "provided" [scope](https://www.baeldung.com/maven-dependency-scopes) are now ignored. In practice, those dependencies are usually not part of an application's production code. They are typically used for compile-time tools such as [Lombok](https://projectlombok.org). Therefore, Sigrid will no longer scan for these dependencies.
- **Code Explorer:** When viewing duplication findings, the user interface now more easily allows you to switch between the different locations of the duplicated code.
- **Sigrid CI:** If you're trying to use Sigrid CI for Open Source Health on a system that doesn't actually contain any open source libraries, the feedback will now explicitly state this.

### January 19, 2026

- **Management dashboard:** You can now click on the technical debt chart to get a more detailed view on *where* in your portfolio technical debt was introduced and/or removed.
- **Sigrid CI:** Open Source Health feedback has been extended to now include feedback on both vulnerability risk and license risk. The latter will only apply if you have defined a [license risk objective](../capabilities/portfolio-objectives.md).
- **On-premise:** Open Source Health is now available in on-premise Sigrid. This is an optional component, [the on-premise instructions](../organization-integration/onpremise-osh-knowledgebase-updater.md) contain more information on how you can set this up.

### January 5, 2026

- Happy new year from everyone at SIG!
- **Sigrid CI:** Sigrid CI for Open Source Health is no longer in beta, and is now available to all Sigrid users with an Open Source Health license. This documentation includes [instructions for enabling Open Source Health in your existing Sigrid CI configuration](../sigridci-integration/using-sigridci.md#adding-open-source-health-feedback-to-an-existing-sigrid-ci-configuration).
- **Sigrid CI:** Open Source Health feedback now explicitly marks transitive dependencies, making it easier to differentiate them from direct dependencies.

### December 15, 2025

- **Management dashboard:** You can now click on the security process charts to drill-down and see *which* systems and teams are responsible for the findings you see in the charts.
- **Open Source Health:** Sigrid can [import SBOMs](../integrations/integration-sbom.md). This has been made more tolerant: If you're trying to import libraries from SBOMs without version numbers, Sigrid will still display them in Open Source Health.

### December 1, 2025

- **Sigrid CI:** The feedback for Open Source Health has been adapted based on your input. We now explicitly show which vulnerable libraries are part of your objective. Previously, vulnerable libraries not part of your objective were not shown at all, but this could be confusing.
- **Sigrid CI:** You would normally define your maintainability objective for the overall maintainability rating. However, Sigrid does allow you to define more fine-grained objectives for individual system properties. This is now also supported for Sigrid CI, so if you (for example) define a specific objective for Unit Complexity, Sigrid CI now checks this and gives you feedback accordingly.
- **Technology support:** Detection for Postgres database code has been simplified.
- **Technology support:** Sigrid uses a list of file and directory patterns that are automatically excluded from its maintainability analysis. This [list of default excludes](https://github.com/Software-Improvement-Group/sigridci/blob/main/resources/default-excludes.txt) is now part of the public Sigrid documentation on GitHub.

### November 17, 2025

- **Sigrid CI:** Sigrid CI for Open Source Health is now in beta. [Contact us](mailto:support@softwareimprovementgroup.com) if you're interested in joining the beta program. You can find more information in our [new documentation on using Sigrid CI](../sigridci-integration/using-sigridci.md).
- **Technology support:** Sigrid now supports [UV](https://docs.astral.sh/uv/) for Open Source Health.
- **Technology support:** Sigrid now supports [Pentaho Data Integration](https://pentaho.com/products/pentaho-data-integration/). The [technology support documentation](../reference/technology-support.md#technology-conversion-configuration) contains more information on how you can publish your systems using this technology.
- **Sigrid API:** Administrators can now use the API to create and delete users. See the [API documentation](../integrations/sigrid-api-documentation.md#creating-users) for more information.

### November 3, 2025

- **Technology support:** The configuration for [Vue](https://vuejs.org) has been simplified. Previously, you needed to manually configure whether you were using Vue with JavaScript or Vue with TypeScript. This is now decided automatically. Old configurations are grandfathered into the new behavior, so there is no need to update your existing configuration.
- **Technology support:** There is no more need to manually configure [SAP UI 5](https://sapui5.hana.ondemand.com), this is now detected automatically. The new behavior is backward compatible, so old configurations will continue to work.
- **Sigrid Local:** Sigrid Local can now be used for [Mendix](https://www.mendix.com) systems.

### October 20, 2025

- **Sigrid API:** You can now retrieve the maintainability of new/changed code using the API. This is the same information that you can find in Sigrid's [delta quality page](../capabilities/system-delta-quality.md). Having API access for this information makes it easier to integrate this data into your own dashboards and reporting. You can find more information in the [API documentation]().
- **Code Explorer:** You can now filter the list of findings by status. For example, you can filter the list to only show findings that were marked as "risk accepted", which allows you to review the rationale for accepting those risks. You can also filter all findings marked as "false positive", to double-check those findings are *actually* false positives. This filter option is available for all types of findings, and accessible from the filter icon in the [Code Explorer page](../capabilities/system-code-explorer.md).
- **Code Explorer:** It is now possible to add remarks to maintainability findings. You can use these remarks to indicate why something needs to be fixed, or why something *shouldn't* be fixed because the alternatives would be worse.

### October 6, 2025

- **Code Explorer:** Exporting the duplication findings to CSV now includes an additional column with the duplication percentage. This is useful for power users that want to e.g. filter on 100% duplicates.
- **Code Explorer:** The performance of loading findings in the Code Explorer has improved significantly. You will mainly notice this if you have a very large system, and are trying to view the total list of findings across the entire system.

### September 22, 2025

- The new menu structure and navigation have been updated based on your feedback. [Let us know](mailto:support@softwareimprovementgroup.com) if you have further feedback, as we'll continue to make updates over the coming months to make Sigrid's user interface easier to use.
- **Open Source Health:** Sigrid is now more tolerant when [importing SBOM files](../integrations/integration-sbom.md). Some tools produce SBOMs that are invalid, leading to issues when trying to import those files into Sigrid. We made Sigrid a bit more tolerant for common errors, so that you can still integrate these SBOMs with Sigrid.
- **Sigrid API:** You can now check your [Sigrid licenses using the API](../integrations/sigrid-api-documentation.md#sigrid-licenses).
- **Technology support:** Sigrid now supports [Normalized Systems](https://normalizedsystems.org) for JavaScript and TypeScript (in addition to Normalized Systems for Java, which was already supported).

### September 8, 2025

- Sigrid has a new menu and navigation structure. Over the years, the number of different pages within Sigrid has grown considerably. This can make certain features hard to find, especially for new users. The new navigation structure makes it easier to discover those features, and also communicates the different between portfolio-level and system-level pages more clearly.
- **Objectives:** You can now add a rationale for [system objectives](../capabilities/objectives.md). You can consider your portfolio objectices as your quality policies. Therefore, system objectives are *exceptions* to those policies. Having the ability to add a rationale helps to communicate *why* that particular system is an exception to your normal policy.
- **Objectives:** It is now possible to define objectives for individual metrics (e.g., unit size in maintainability), not just for the overall quality ratings. This is a power user feature, intended for sitations where defining overall targets is too high-level or not actionable enough. You can find out more in the [objectives documentation](../capabilities/portfolio-objectives.md). Defining objectives for individual metrics is supported for both portfolio objectives and system objectives. For system objectives, you can define objectives either using the Sigrid user interface or using the [API](../integrations/sigrid-api-documentation.md#defining-and-editing-system-objectives).
- **Technology support:** When using React, the [useCallback construct](https://react.dev/reference/react/useCallback) is now considered a unit by Sigrid. After many discussions with React developers, we came to the conclusion that it would be reasonable to extend our definition of React units to include this construct. This leads to findings and advice that is more in line with current React best practices, and is therefore more actionable.
- **Technology support:** Sigrid is now able to detect dependencies between C# and Visual Basic, and vice versa. This leads to enhanced architecture insights for systems using a combination of these technologies.

### August 11, 2025

- **Architecture Quality:** Added the option to [label components to indicate their purpose within the architecture](../capabilities/architecture-quality.md#labeling-components-to-communicate-their-role-in-the-architecture). Using this option influences both the visualization and the metrics. It can be used to add more architecture *context* to Sigrid, which is helpful when communicating how certain findings should be interpreted.
- **Objectives:** It is now possible to document a [rationale for system objectives](../capabilities/portfolio-objectives.md#importance-of-the-rationale-field). System objectives can be seen as exceptions to your normal quality policies. This makes it important to know *why* this exception exists. Having the option to write a rationale allows you to document this reason in Sigrid.
- **Open Source Health:** [Gradle version catalogs](https://docs.gradle.org/current/userguide/version_catalogs.html) are now supported. Dependencies defines in these version catalogs are picked up by Sigrid and shown alongside Gradle dependencies defined in the "classic" style.
- **Open Source Health:** Sigrid now supports [additional upload options for Gradle dependencies](../capabilities/osh-upload-instructions.md#gradle-dependency-tree-files).
- **Open Source Health:** Sigrid now also detects licenses embedded as plain text in [Maven POM files](https://maven.apache.org/guides/introduction/introduction-to-the-pom.html). This allows Sigrid to determine the license for such libraries, even if they did not "offically" register their license with Maven Central.
- **Open Source Health:** The [configuration options to exclude license risk and activity risk](../reference/analysis-scope-configuration.md#exclude-open-source-health-risks) now support regular expressions.
- **Report Generator:** A report based on [Sigrid objectives](../capabilities/portfolio-objectives.md) has been added to the [Report Generator](https://github.com/Software-Improvement-Group/sigrid-report-generator). This report contains the overall trend as well as a breakdown into teams.

### July 28, 2025

- **Management dashboard:** A beta version of [the new management dashboard](../capabilities/management-dashboard.md) is now available to all Sigrid users that have the Security and/or the Open Source Health license. If you do *not* have these licenses, you will receive access to the beta version of the dashboard at a later time.
- **Scope configuration:** The technology configuration for React has been simplified. Previously, you needed to explicitly configure whether you were using React. People found this complicated, especially for systems that use both React and "plain" JavaScript/TypeScript. This is now much more simple: If you're using JavaScript or TypeScript, Sigrid will automatically detect whether you're using React in those files. This change is backward compatible, so old configurations will continue to work.
- You might have noticed that Sigrid looks a bit different. Sigrid's color scheme has been updated as part of SIG's brand refresh.

### July 14, 2025

- **Maintainability:** The maintainability benchmark view is now available in Sigrid. This visualization is used often in SIG consultancy and the Report Generator, but is now also available from Sigrid itself.
- **Open Source Health:** Sigrid now recognizes open source libraries with "and"/"or" licenses, which are commonly used in the [SPDX license ID](https://spdx.dev/learn/handling-license-info/). The license risk is then based on the most permissive part of the license.
- **Report Generator:** The Report Generator can now also generate the [system maintainability one-pager](https://github.com/Software-Improvement-Group/sigrid-report-generator#generating-standard-reports). This is a "classic" SIG report that, as the name implies, focuses on the maintainability trend for an single system.
- **Technology support:** In Kotlin, [single expression functions](https://medium.com/@husayn.fakher/understanding-single-expression-functions-in-kotlin-10-questions-answered-09bacf6789e8) are now considered as units by Sigrid. This will result in feedback that is both more fair and more actionable.

### June 30, 2025

- **Mendix QSM:** Sigrid now supports [Mendix MPR version 2](https://medium.com/@anjaanabishek/still-on-mendix-mpr-v1-heres-why-it-s-time-to-upgrade-to-mpr-v2-38092567fe6e).
- **Mendix QSM:** Sigrid will now find more licenses for open source libraries in JAR files. Previously, Sigrid could only find the license if it was published by the library author. Sigrid will now also scan other sources, including licenses embedded in the JAR file itself.
- **Open Source Health:** Sigrid can [import SBOM files](../integrations/integration-sbom.md) to show open source libraries imported from external sources alongside open source libraries found in your codebase. The [Sigrid configuration](analysis-scope-configuration.md#configuring-sbom-import) now allows you to customize how the SBOM contents should be imported.
- **Sigrid API:** You can now access the [maintainability refactoring candidates using the Sigrid API](../integrations/sigrid-api-documentation.md#maintainability-refactoring-candidates). This provides you with the same information you get from the refactoring candidates page in Sigrid.
- **Sigrid API:** In addition to the security *findings*, which were already available via the API, you can now also obtain the [security ratings for all systems in your portfolio](../integrations/sigrid-api-documentation.md#security-ratings).
- **Report Generator:** The [modernization report](../capabilities/reports/modernization-report.md) has been expanded with additional visualizations.

### June 16, 2025

- **The SIG model update 2025 is now available.** Every year, SIG updates its quality models based on the SIG benchmark and industry trends. So what are the key changes?
  - **Maintainability:**
    - We see a strong trend in the market towards smaller systems. This trend is accelerating to the point that modern software landscapes increasingly consist of many small, interconnected systems. The latest benchmark calibration reflects this trend, by taking smaller systems into the calibration set. As a result, the volume metric is recalibrated, meaning lower scores for larger systems. You can notice this in a slight drop of the volume metric.
  - **Architecture Quality:**
    - A new Component Adjacency metric has been added to the model. It measures the number of components that are connected to a component, via either incoming or outgoing dependencies. The fewer number of adjacent components, the easier it is to maintain a component independently. This new metric captures aspects of coupling that were not fully covered by the existing metrics.
    - The Code Reuse metric has been removed, as it overlaps too much with the Duplication metric in the maintainability model. It remains possible to visualize cross-component duplication in the architecture view, but this no longer affects the architecture rating.
    - The Bounded Evolution metric has been adjusted so that it considers forms of "temporal coupling", i.e. situations where changes in component A necessitate changes in component B.
  - **Open Source Health:**
    - For open source libraries with multiple licenses, Sigrid will now consider license risk based on the least restrictive license, instead of the most restrictive license. This change aligns to how most organizations assess license risk for multi-licensed libraries.
    - For transitive libraries, Sigrid will now only count the vulnerability risk and license risk towards your rating. This means that other risks, such as freshness, do *not* count towards the rating for transitive libraries. See the documentation on [transitive dependency risk](../capabilities/system-open-source-health.md#how-does-sigrid-handle-transitive-dependencies) for more information.
  - **Security:**
    - SIG now also benchmarks security, so that you can see the benchmarked star ratings alongside the underlying security findings. This makes it easier to compare yourself against the market. You can read more in the [guidelines for managing security across your portfolio](../workflows/best-practices-security.md).
  - **Universal components across Sigrid:** Previously, all Sigrid capabilities supported their own component structure. As of the 2025 model, all Sigrid capabilities now use the same component structure as defined in the [Sigrid configuration](analysis-scope-configuration.md#defining-components). This leads to a more consistent view across Sigrid.
  - Your systems will be automatically updated to the new version. However, it is possible to continue using an older version of the model, if you are unable or unwilling to update. You can configure this in the [Sigrid configuration](analysis-scope-configuration.md#configuring-the-sig-maintainability-model-version).

### June 2, 2025

- **Technology support:** Sigrid now recognizes [inject dependencies in Angular](https://angular.dev/api/core/inject). If you are using these dependencies in your Angular systems, you will start seeing them across Sigrid.
- **Integrations:** The integration between [Sigrid and Siemens Polarion](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/polarion-integration) has been extended. In addition to Open Source Health and SBOM information, the integration now also provides data on security findings and on Sigrid ratings to Polarion.
- **Report Generator:** You can now [generate modernization reports using the Report Generator](https://github.com/Software-Improvement-Group/sigrid-report-generator). This report acts as input for your modernization plan, and shows information such as the estimated modernization effort. This information helps your organization to determine which modernization initiatives provide the best return-on-investment from a technical perspective.
- **Sigrid API:** You can now obtain the "raw" maintainability analysis results via the Sigrid API. This feature is intended for power users, that want to perform custom analyses. You can find more information in the [API documentation](../integrations/sigrid-api-documentation.md#maintainability-data).

### May 19, 2025

- **Management dashboard:** A beta version of the new management dashboard is now available to early adopters. Contact [SIG support](mailto:support@softwareimprovementgroup.com) if you're interested to use this new dashboard.
- **Technology support:** Kotlin technology support has been extended with support for [primary constructors](https://www.baeldung.com/kotlin/constructors) and [external/internal packages](https://kotlinlang.org/spec/packages-and-imports.html).
- **Sigrid integrations:** A standardized [issue tracker export](https://github.com/Software-Improvement-Group/sigrid-integrations/tree/main/issue-tracker-export) is now available on GitHub. This allows you to export your issue tracker and publish to SIG, for use in SIG consultancy services. The issue tracker export is open source, to make it transparent on which data is exported and how.

### April 22, 2025

- **Sigrid API:** Sigrid is able to export all Open Source Health findings into an SBOM. The format of this SBOM was updated from CycloneDX version 1.5 to version 1.6. Refer to [the API documentation](../integrations/sigrid-api-documentation.md#open-source-health-findings-and-ratings) on how to use this SBOM export.

### April 7, 2025

- **Security:** The [portfolio-level security dashboard](../capabilities/portfolio-overview.md) now shows the trend of open versus resolved findings, per month. Shows the number of open security findings (new and existing) and resolved findings each month. A healthy process resolves more findings than it opens.
- **Sigrid CI:** Feedback from Sigrid CI now also included refactoring candidates that have been fixed. This information is not intended as "work items", it's purely positive feedback that is meant to encourage small refactorings as part of the normal development process.
- **Sigrid CI**: If you have a pipeline that operates on *multiple* Git repositories, Sigrid CI will now export the repository history for each repository. Most people will not actually notice this change, as it's most common to have one pipeline operate on one repository. However, if you're in the minority of people that uses a pipeline that combines multiple repositories, this change means you can now use Sigrid CI out-of-the-box instead of needing to manually configure things.
- **Open Source Health:** Sigrid reports on open source libraries in [JAR files](https://en.wikipedia.org/wiki/JAR_(file_format)). In most cases, a JAR file contains exactly one library. However, there are rare cases where people use a "fat" or "shadowed" JAR file that contains *multiple* open source libraries. Sigrid will now only report on the contents of those JAR files if the [transitive option](analysis-scope-configuration.md#open-source-health) is enabled in the configuration.

### March 24, 2025

- **New management dashboard:** SIG is working on an entirely new Sigrid dashboard targeting a management audience. Once this is released, you will be able to choose whether you want your landing page to be the existing (more technical) dashboard, or the new management dashboard. [Let us know](mailto:support@softwareimprovementgroup.com) if you're interested in this new management dashboard, and you want to be involved in its creation during the beta phase.
- **Open Source Health:** It is possible to [accept certain Open Source Health risks in the configuration file](analysis-scope-configuration.md#exclude-open-source-health-risks). Previously, it was not possible in the Sigrid user interface to differentiate between "there is no risk" versus "the risk has been accepted". This has been changed so that "green" always means there is no risk.
- **Security:** The security finding page now includes feedback buttons to indicate if findings are clear and useful. This feedback is then used by SIG to improve Sigrid. Note we already used similar feedback buttons in Sigrid CI, this change is about bringing the same mechanism to security findings.
- **Technology support:** In [Vue.js](https://vuejs.org), [computed properties](https://vuejs.org/guide/essentials/computed) are now also considered to be units. This leads to Maintainability and Architecture findings that are more in line with teams using Vue.js according to best practices.
- **Technology support:** Open Source Health now supports [pub.dev](https://pub.dev), which is commonly used to manage open source dependencies for Dart/Flutter apps.

### March 10, 2025

- **Refactoring Candidates - Component Entanglement** Sigrid now produces refactoring candidates related to communication density, a measure under the Component Entanglement metric for maintainability. These new refactoring candidates provide insight into the number of communication lines incident to a targeted component and detail if this communication is excessive according to the Maintainability model's thresholds for this metric.
  - These Refactoring candidates are in addition to the refactoring candidates already in place for Component Entanglement that relate to architectural anti-patterns (Cyclic dependencies, Transitive dependencies), which are additional contributing factors to the metric score alongside communication density.
- **Architecture Quality - UX improvements** It is now possible to hide all components on the canvas in order to allow for a gradual buildup of the architecture canvas via "unhiding" targeted components. This was done to allow for greater control over what is shown in the canvas and to help mitigate "noise" when investigating the system's structure and communication lines. Hiding of all components is done either via the "..." menu on the system/root node in the file tree (select "hide all children" to empty the canvas, individual components can be unhidden via the "unhide" toggle to rebuild the canvas in a targeted manner).
  - Similiary, it is possible now to also pin all elements on the canvas. Note that pinning always takes precedence over hiding, so if you pin a component and then chose to hide all components from the canvas via the root node in the file tree, the pinned component will remain in view until it is explicitly unpinned!
- **Architecture Quality - Knowledge Distribution improvements** We have updated the data details panel under the Knowledge Distribution metric to reflect authorship rather than FTE. This was done to better reflect the key element that influences this scoring of this metric - the number of average authors that maintain a given component or system element.
- **Architecture Quality - Dependency Descriptions** In addition to the existing "type" field, we have introduced a new field in the dependency table that provides additional insight into the nature of a dependency under a selected communication line. The "description" field provides additional context on the dependency in order to better understand what the dependency actually is and help with further triage (ex. A dependency with Type = "Code Call" may have the Description "Java Code Call" or "JavaScript Code Call" to better differentiate the types).

### February 24, 2025

- **Sigrid CI:** The feedback in Sigrid CI will now directly link to the corresponding files in your development platform. This allows you to quickly go back-and-forth between Sigrid feedback and the actual code changes. This feature is supported on GitHub, GitLab, and Azure DevOps.
- **Technology support:** Added support for [SwiftPM](https://www.swift.org/documentation/package-manager/). You will now be able to see your SwiftPM dependencies in Sigrid's Open Source Health page, including freshness and license information. Vulnerability information is not yet available, as there is no "official" central registry that publishes vulnerability data for SwiftPM.
- **Documentation:** You might have noticed this documentation looks a bit different to what you're used to. The documentation now uses SIG's new brand identity, which you'll also see appear across Sigrid later in 2025.

### February 10, 2025

- **Integrations:** All Sigrid integrations can now be found in the [Sigrid Integrations repository on GitHub](https://github.com/Software-Improvement-Group/sigrid-integrations).
- **Refactoring candidates:** You will now receive additional refactoring candidates for the Component Entanglement metric. This helps to get more guidance on how to improve this metric.

### January 13, 2025

- **Maintainability - System Overview:** We have updated the churn metrics in the system overview to reflect the number of files that have been added/changed/removed rather than raw Lines of Code to ensure consistency with the churn information shown in Delta Quality.
- **Maintainability - System Overview:** The Risk Profile bar chart option now includes percentage counts for each risk category when hovering over a bar. These percentage counts are also included in the .CSV export when viewing Risk Profiles.
- **Delta Quality - Files list:** It is now possible to filter the added/changed/removed files lists based on the utilized technology and/or system component that the file resides. This allows the file table for each context to be truncated for a specific scope to assist in analysis and triage of specific areas of the code base that have undergone churn.
- **Delta Quality - Files List:** We have fixed an issue where sorting on column headers did not work properly for the Removed Code files table.
- **Code Explorer:** Findings are now sortable via the column headers in the findings table. User can now sort by either descending/ascending values when clicking on a column header.
- **Refactoring Candidates:** We have added a dedicated count for the number of occurrences a code clone is found across the system for all Duplication Refactoring Candidates. Occurence count can be found within the finding details for a specific refactoring candidate. This change also adds a new sortable column for Duplication Refactoring Candidates in Code Explorer.
- **Objectives Overview:** Sigrid now provides better explanations for the various objective types and how they can relate to business goals.
- **Objectives - Capability Pages:** Objective Overviews are now available on the portfolio overview for OSH and Security. These tables present a count of which systems within your portfolio have their capability specific objectives met / not met / not set, as well as the count of systems that have yet to be scanned and their objective status is unable to be determined.

### December 23, 2024

- Happy holidays from everyone at SIG! If you check the user icon in Sigrid's menu bar, you might find something appropriate for the season.
- **Sigrid CI:** You can now define [proxy settings for Sigrid CI](client-script-usage.md).
- **Technology support:** Added support for the [Styled Components](https://styled-components.com) framework.

### December 16, 2024

- **Delta Quality:** The details list for new/changed/deleted code now includes a volume indicator. This allows you to identify which files were changed the most during that time period.
- **System maintainability dashboard**: The risk profile charts now have a legend that explains what the red/orange/yellow/green risk categories mean, making both the charts and the dashboard in general easier to interpret.
- **Refactoring candidates:** Duplication refactoring candidates now show both the total amount of *duplicated* code, and the amount of *redundant code*. The latter indicates the number of copies, i.e. is the duplicated across 2 files or across 100 files. This information can assist in prioritization when deciding which of these issues to fix first.
- **Refactoring candidates:** Duplication refactoring candidates now include a component filter, allowing you to focus on duplicates in specific components.
- **Technology support:** A beta version of the new Mendix microflow/nanoflow is now available. Sigrid will now visualize microflows/nanoflows in a more graphical way, which is more familiar to Mendix developers. The [Code Explorer documentation](../capabilities/system-code-explorer.md#navigating-low-code-technologies) contains screenshots and more information. Contact SIG if you want to be involved in beta-testing this new analysis before it becomes generally available.
- **Technology support:** Added support for the [Svelte framework](https://svelte.dev). See the [technology support documentation](technology-support.md#technology-conversion-configuration) for instructions on how you can publish your Svelte project to Sigrid.

### December 2, 2024

- **New/Changed Code Quality:** The detail page now includes a search field, so you can more easily locate specific files.
- **Refactoring Candidates:** The refactoring candidates page for Component Entanglement now provides additional details on the number of findings in each category.
- **Code Explorer:** The tree map in the Code Explorer can now toggle between per-directory and per-component. This gives power users more detailed analysis features to work with.
- **Sigrid API:** Added an [example script](https://github.com/Software-Improvement-Group/sigridci/tree/main/examples/get-scope-file) that shows how to extract the [scope configuration file](analysis-scope-configuration.md) using the API.
- **Configuration:** The [configuration option to remove dependencies](analysis-scope-configuration.md#manually-removing-architecture-dependencies) now works universally across Sigrid. This option already existed before, but it was limited to the architecture view. The option has now been extended to that it works everywhere.

### November 18, 2024

- **Maintainability dashboard:** Test code volume (in person years) is now available as a metric across Sigrid.
- **Code Explorer:** It is now possible to export the list of findings. This is helpful when you want to further process findings outside Sigrid.
- **Code Explorer:** You now have the option to use either the directory structure or the component structure for the tree map in the center of the Code Explorer. This is mainly for power users that want to change views to get different insights when analyzing results.
- **Sigrid API:** The maintainability end points now also return the volume of the system, in both person years and in lines of code.

### November 4, 2024

- **Objectives:** The portfolio objectives dashboard now allows you to drag-and-drop objectives to indicate precedence.
- **Code Explorer:** All files in the system are now shown by the Code Explorer. Previously, only files in scope for the maintainability rating were shown.
- **Maintainability:** Introduced a new sytem-level maintainability dashboard, that includes several new visualization.
- **Sigrid CI:** Tweaked pull request feedback to avoid it becoming excessively long when changing files that contain a lot of technical debt.

### October 21, 2024

- **Open Source Health:** Removed dependencies are now depicted as "grayed out" in the list of open source dependencies. This helps to avoid confusion, as people might inadvertently think those dependencies are still in use.
- **Architecture Quality:** Selecting a component now provides an AI-generated summary with Sigrid's architecture findings for that component. You can access the summary using the AI button located at the right-side of the page.
- **Technology Support:** Improved support for [Gradle/Kotlin](https://gradle.org/kotlin/).

### October 7, 2024

- **Objectives:** The drill-down page, where you can see objective progress for all systems in your portfolio, now also shows a delta indicator. This is in addition to the overall delta indicator displayed in the portfolio objectives dashboard. This helps you to identify systems where things aren't progressing as expected, or reversely, which systems have improved the most.
- **Security:** Sigrid now offers the *Sigrid Security for Embedded Systems* license. As the name implies, this focuses specifically on software used in embedded systems. It adds support for additional security standards, and introduces rules to check compliance against those standards. Most of the focus is on C and C++, since those technologies remain the lingua franca for embedded systems.
- **Open Source Health:** Added support for [NuGet lock files](https://devblogs.microsoft.com/nuget/enable-repeatable-package-restores-using-a-lock-file/). You can [configure Sigrid to show transitive dependencies](analysis-scope-configuration.md#open-source-health). If you enable this option, Sigrid will scan your NuGet lock files for those transitive dependencies, and display them in Sigrid alongside your direct dependencies.
- **Sigrid CI:** Improved validation for the [scope configuration file](analysis-scope-configuration.md). You will now get more and more detailed feedback, and because you get thise feedback *before* you code is ever sent to Sigrid, this leads to a faster feedback loop to detect and fix configuration errors.
- **Configuration:** You can now change your organization's display name using the "metadata" in the menu. This option is only available to Sigrid administrators.

### September 23, 2024

- **Scope configuration:** Sigrid now supports automatic component detection, which is based on the SIG knowledge base. Manually defining components is still possible if you want to override the default configuration, or if you're using a project-specific component structure. Refer to the [updated documentation](analysis-scope-configuration.md#defining-components) for an overview of when and how to use the various options.
- **Sigrid CI:** Validation of [scope configuration files](analysis-scope-configuration.md) has been improved. You will now receive more feedback on configuration errors. If you use Sigrid CI, you will get this feedback immediately, before Sigrid starts the analysis and before your code is even published. This faster feedback loop is helpful to spot and fix configuration errors in a timely fashion.

### September 9, 2024

- **Objectives:** The objectives dashboard now includes filter options, which allow you to track objectives status and trend for certain teams, certain business criticiality, etc. This helps you to create custom dashboards or reports for certain sections of your portfolio.
- **Sigrid CI:** The Sigrid CI feedback now shows both the maintainability of the system as a whole, *and* the maintainability of the files you changed... before you changed them. This makes it easier to see if you managed to improve those files during your changes. This fits with Sigrid CI's goal of incremental improvement: As long as you keep improving your code *towards* your objective, you will get there eventually.
- **Architecture Quality:** The user interface for Architecture Quality's pinning/hiding components, saved views, and the summary have all been improved. These changes combined make it easier to navugate the architecture view.

### August 26, 2024

- **Maintainability:** The SIG Maintainability Model 2024 has been released. SIG models are recalibrated yearly, to reflect current industry trends and best practices. You can find an overview of the new model version in the updated [Guidance for Producers](https://softwareimprovementgroup.com/wp-content/uploads/SIG-TUViT-Evaluation-Criteria-Trusted-Product-Maintainability-Guidance-for-producers.pdf) document.
- **Architecture Quality:** SIG's Architecture Quality Model is *also* benchmarked, and is now also recalibrated on a yearly basis. You can find documentation for the new model in the [Guidance for Producers](https://www.softwareimprovementgroup.com/wp-content/uploads/Guidance-for-producers-Architecture-Quality-Model.pdf).
- **Objectives:** The objectives dashboard now shows both portfolio objectives and system objectives in a single unified view. This makes it easier to track objective compliance across your portfolio, without having to navigate across multiple pages.
- **Sigrid CI:** The Sigrid CI feedback for GitLab has been improved to be more in line with the feedback for GitHub and Azure DevOps, it is now more visual and requires less clicks to access. Refer to the [integration instructions for GitLab](../sigridci-integration/gitlab.md) for how to enable this for your pipeline.

### August 12, 2024

- **Security:** It is now possible to disable/exclude specific rules in the configuration. Refer to the [security configuration](analysis-scope-configuration.md#third-party-findings) for more information.
- **Security:** Secure software requires security awareness as part of your organizational culture. Adding links to people's daily workflow can help to keep security top-of-mind. You can use the [Sigrid API](../integrations/sigrid-api-documentation.md) for this. One example of such a workflow is [Slack](https://slack.com), which tends to be used heavily by development teams. We have added an example of [daily Slack alerts based on Sigrid security findings](https://github.com/Software-Improvement-Group/sigridci/tree/main/examples/slack-security-findings), which you can use and/or customize.
- **Open Source Health:** It is now possible to exclude certain risks from Sigrid's Open Source Health analysis. See the [Open Source Health documentation](../capabilities/system-open-source-health.md#excluding-risks) for *when* to use this options, and the [configuration options](analysis-scope-configuration.md#exclude-open-source-health-risks) for *how* to use these options.
- **Architecture Quality:** Architecture Quality now supports [saved views](../capabilities/architecture-quality.md#saving-architectural-views), which allows you to create and save specific views from the architecture explorer for later review or documentation purposes.
- **Technology support:** Added support for the [NGRX framework](https://ngrx.io). This support is now part of the existing TypeScript analysis, so no configuration changes are needed.

### July 15, 2024

- **Objectives dashboard:** The dashboard now shows progress over time for all objectives. The time period for this comparison can be selected using the calendar in the top-right, in the same way as other trend graphs across Sigrid.
- **Architecture Quality:** Added the option to pin components to the view. This allows you to create customized views, which is helpful when you want to focus on or emphasize certain components. The [architecture quality documentation](../capabilities/architecture-quality.md#pinning-and-hiding-architecture-components) contains more information on when and how you can use this feature.
- **Technology support:** Added support for the JDE technology, formerly known as [JD Edwards EnterpriseOne](https://www.oracle.com/nl/applications/jd-edwards-enterpriseone/). Refer to the [technology support list](technology-support.md) for details.

### July 1, 2024

- **Architecture Quality:** You can now hide components in the architecture diagram. This can help to simplify the diagram when working with large and/or complicated architectures.
- **Sigrid API:** It is now possible to [remove sub-systems](../integrations/sigrid-api-documentation.md#removing-subsystems) using  the API.

### June 17, 2024

- **Sigrid CI:** Pull request comments are now also available for Azure DevOps, in addition to GitHub. This makes the Sigrid CI feedback easier to process, since it's more visual and requires less clicks. See the [Sigrid CI instructions for Azure DevOps](../sigridci-integration/azure-devops.md) for how to enable this in your pipeline.
- **Technology support:** Improved dependency detection for Visual Basic .NET.

### June 3, 2024

- **Documentation:** The workflows section now provides [guidelines on how organizations should set themselves up to achieve high-quality software](../workflows/best-practices-organization.md).
- **Open Source Health:** Open Source Health now uses benchmarked star ratings, similar to Maintainability and Architecture Quality. This makes it easier to interpret whether you are doing well relative to the market. You can find out more on how to use Open Source Health in your organization [here](../workflows/best-practices-osh.md), and more about the Open Source Health star ratings [here](quality-model-documents/open-source-health.md).
- **User management:** The list of user roles has been extended with the new Maintainer role, which now exists alongside the existing User and Administrator role. You can find out more on user roles [here](../organization-integration/usermanagement.md#authorized-actions-based-on-user-type).
- **Sigrid CI:** The documentation has been extended for using [Sigrid CI in combination with Mendix QSM on Azure DevOps](../sigridci-integration/mendix-azure.md).

### May 21, 2024

- **Technology support:** Dependency detection for Go has been improved.
- **Open Source Health:** For NPM libraries, Sigrid now supports libraries that changed license at some point in time. Previously, Sigrid would report on the library's *current* license, but this has been changed to report the license of the library version that is actually being used.
- **Sigrid API:** The API has been extended with end points to retrieve the status of both portfolio and system objectives, including the current and previous status of those objectives. Refer to the [API documentation](../integrations/sigrid-api-documentation.md) for more information.

### May 6, 2024

- **Sigrid API:** The API has been extended with a new end point to obtain the full architecture graph used for Sigrid's [Architecture Quality page](../capabilities/architecture-quality.md). This is on top of the end point to retrieve the Architecture Quality *ratings*, which already existed. Refer to the [Sigrid API documentation](../integrations/sigrid-api-documentation#architecture-quality-data) for details.
- **Architecture Quality:** Further customization options have been added. It was already possible to customize the architecture view by adding or removing dependencies in the configuration. This has been extended to also allow the addition of system elements, such as components, databases, or middleware. See the [Architecture Quality configuration documentation](analysis-scope-configuration.md#manually-specifying-architecture-elements) for details.

### April 22, 2024

- **AI augmentation:** Sigrid now provides AI explanations for findings. The AI explanations cover 5 Sigrid capabilities (Maintainability, Security, Reliability, Performance Efficiency, Cloud Readiness) and more than 30 different technologies. Find out more on [how Sigrid uses AI](ai-explanations.md).
- **Sigrid CI:** If you have deactivated a system, Sigrid CI will no longer run. This was done to prevent "zombie systems", where Sigrid CI is still in the pipeline despite the system no longer appearing in the Sigrid dashboard.

### March 24, 2024

- **Technology support:** Improved support for Mendix, we allow branch names including spaces to be onboarded.
- **Technology support:** Improved support for Rust unit detection, dependency detection, and test code identification.

### March 11, 2024

- **Objectives:** The Portfolio Objectives page now allows you to drill-down, which helps you to determine which teams and systems are compliant versus non-compliant.
- **User management:** It is now possible to use the Sigrid API for Sigrid user management. This allows for more automation and integration options. The [Sigrid API documentation](../integrations/sigrid-api-documentation.md) contains more information.
- **Technology support:** Improved support for Rust, including better automatic detection of test code.
- **Technology support:** Open Source Health now supports [Cargo](https://crates.io), which is typically used in combination with `crates.io` for dependency management in Rust systems.
- **Open Source Health:** Sigrid now supports CycloneDX SBOM version 1.5. Find out more about [importing your SBOM into Sigrid](../integrations/integration-sbom.md ).
- **Architecture Quality:** When using database technologies, stored procedures and tables are now handled differently in the architecture visualization. Previously, they looked the same visually. Separating stored procedure calls from data access, and using different colors, makes it easier to understand the system's architecture.

### February 26, 2024

- **On-premise:** The documentation for Sigrid On-Premise is now also available from this documentation. This was previously covered by a series of PDF documents, but having all Sigrid documentation in a central location makes it easier to navigate.
- **User management:** Added support for user groups. This makes it significantly easier to manage Sigrid access for portfolios with large numbers of systems and/or large numbers of people. You can find more information on how to use user groups in [the extended user management documentation](../organization-integration/usermanagement.md).
- **User management:** It is now possible to change the default access rights for Single Sign-On Users. You can choose between no access (which is the default) or access to all systems. The latter is both more suitable and more convenient for organizations that have a culture of transparency, where everyone can see the entire Sigrid portfolio. This is an organization-level setting, so contact SIG support to discuss how to change this setting if you're interested.
- **Technology support:** Improved Kotlin dependency detection. This removes incorrectly detected dependencies to constructors.
- **Open Source Health:** Improved support for Maven properties.
- **Open Source Health:** The [SIG Open Source Health quality model](quality-model-documents/open-source-health.md) is now documented.

### February 12, 2024

- **Sigrid CI:** The output directory where Sigrid CI saves feedback is now a configurable. See the [options reference](client-script-usage.md) for details.
- **Open Source Health:** The Sigrid user interface now shows whether dependencies are direct or transitive (currently only for Maven and NPM). This is helpful when using the [transitive option for Open Source Health](analysis-scope-configuration.md#open-source-health), as it allows you to quickly determine a dependency's origin.
- **User management:** It is now possible to force MFA (Multi Factor Authentication) for Sigrid users. Contact SIG support for guidance on how to best introduce this option for existing Sigrid accounts.

### January 29, 2024

- **Sigrid CI:** Sigrid CI now supports 41 additional technologies. The [technology support list](technology-support.md) has been updated to reflect the updated support.
- **Sigrid API:** You can now also use the API to retrieve Architecture Quality ratings. Refer to the [API documentation](../integrations/sigrid-api-documentation.md#architecture-quality-ratings) for more information.

### January 15, 2024

- **Objectives:** It is now possible to set portfolio objectives that consider technology, business context, lifecycle phase, and deployment type. This allows you to use Sigrid to define policies. For example, security requirements tend to be more strict for public-facing systems than for internal systems. Similarly, objectives tend to be more lenient for legacy systems, since they are approaching the end of their life cycle. You can use portfolio objectives to consider these aspects, so you can define objectives for your landscape without having to define them for every single system individually.
- **User management:** Sigrid now also supports Single Sign-On integration based on [OpenID Connect](https://auth0.com/docs/authenticate/protocols/openid-connect-protocol). This support is added in addition to the existing SAML-based integration support.
- **User management:** Your Sigrid administrators now have the ability to reset their users' MFA (multi factor authentication). Previously this could only be done by SIG support.
- **Technology support:** Updated support for various TypeScript frameworks. The number of TypeScript frameworks is pretty much infinite, so please reach out if you believe SIG does not adequately support your preferred framework.
- **Technology support:** Added support for new versions of [Poetry](https://python-poetry.org).
- **Technology support:** Added support for the Baan 4GL programming language.

### November 20, 2023

- **Dashboard:** It is now possible to view progress towards your portfolio objectives in two ways: Via the overall Sigrid portfolio dashboard (which already existed), and via the newly added "objectives" page. The latter gives you a more high-level overview of your overall objectives, without diving into the specifics regarding teams or systems. You can find more information in the [portfolio objectives documentation](../capabilities/portfolio-objectives.md).
- **Open Source Health:** Sigrid is now able to import SBOM (Software Bill Of Materials) produced by other tools. The [SBOM standard](https://en.wikipedia.org/wiki/Software_supply_chain) is emerging as the de-facto standard for software supply chains. Sigrid was already able to *export* SBOM information, but it is now also able to *import* SBOMs. Instructions are available on how to [import SBOMs into Sigrid](../integrations/integration-sbom.md).

### November 6, 2023

- **Architecture Quality:** Architecture Quality is now part of the Sigrid base license! Don't miss our [Ask Me Anything](https://www.softwareimprovementgroup.com/events/sigrid-ask-me-anything/) session on November 23, which we'll use to answer questions about this new capability.
- **Architecture Quality:** Architecture Quality now includes an optional tree view. This can be used as a secondary way of navigating your architecture, in addition to the main architecture visualization.
- **Architecture Quality:** Architecture Quality now has a search option. This allows you to quickly find system elements within your architecture, such as components, files, end points, or databases.

<img src="../images/aq-search.png" width="200" />

- **Architecture Quality:** The metric detail panel now includes the option to export the measurement results to Excel.
- **Open Source Health:** Sigrid can now identify the [Reciprocal Public License](https://opensource.org/license/rpl-1-5/). For commercial organizations using open source software, this license is seen as high risk due to its requirements.

### October 23, 2023

- **On-boarding:** It is now possible for all users to on-board additional systems to Sigrid. However, you might not be able to access the analysis results for your system in Sigrid until you have been given permission by your Sigrid administrator.
- **Technology support:** Added support for the [Elixir](https://elixir-lang.org) programming language.
- **Maintainability:** The maintainability overview page now shows system volume in lines of code, in addition to the system volume in person years that was already displayed. Person years is easier to interpret by non-technical users, but technical users asked to *also* show the lines of code as they find it easier to interpret this number.
- **Architecture Quality:** The [configuration options](analysis-scope-configuration.html#architecture-quality) for `grouping` now support regular expressions for more advanced/powerful configuration.

### October 9, 2023

- **Sigrid CI:** The Sigrid CI output for GitHub has been significantly improved:
  - First, Sigrid CI will now pass as long as your code improved *towards* your quality objectives. Previously, you had to *meet* your quality objectives for every single change. The old behavior can lead to frustration when you're maintaining legacy code and are trying to improve it: you can make significant improvements, but Sigrid CI would nevertheless fail your changes for not improving them *enough*. In retrospect this behavior is a bit too strict, especially in situations where the legacy code has significant technical debt but the quality objectives are very ambitious. The new behavior is much more encouraging in this type of situation, and the focus on incremental improvement also combines very well with an agile mindset.
  - We also changed the structure of the Sigrid CI feedback. The feedback now follows the structure of an agile retrospective; we first focus on what went well, then on what could be better. This means more focus on the actual changes, and less focus on previously existing technical debt. We have discussed and validated this with many developers and they found this way of communicating feedback to be more fair.
  - Finally, Sigrid CI feedback can now be displayed directly in the GitHub pull request, removing the need for additional clicks.
  - Refer to the [GitHub integration documentation](../sigridci-integration/github-actions.md) for more information on how to integrate the new output in your pipeline.
  - These improvements are initially provided for the Sigrid CI GitHub integration since it's the most used. Over the coming months, we will work towards bringing similar improvements to Sigrid CI integrations for other development platforms, prioritizing by usage.

<img src="../images/github-markdown.png" width="350" />

- **Technology support:** We have improved dependency detection for Kotlin. This means you might notice more dependencies for your Kotlin systems in Maintainability, Architecture Quality, and Code Explorer.
- **Architecture Quality:** The terminology for the Knowledge Distribution metric has been changed, to make it more clear what is actually measured and how these numbers should be interpreted.

### September 25, 2023

- **Security:** Added "External Integrations" category. Moved [OSH](../capabilities/osh-upload-instructions.md) and [REST API](../integrations/sigrid-api-documentation.md) pages there. Added [SAST (static analysis tooling)](../integrations/integration-security.md) explanation page. Specifically added separate pages for integration with [Checkmarx](../integrations/integration-security-checkmarx.md) and [Fortify](../integrations/integration-security-fortify.md).
- **Security:** Large additions in the [system security page](../capabilities/system-security.md), e.g. [filtering security results](../capabilities/system-security.md#filtering-results-for-false-positives-starting-with-open-source-vulnerabilities) and [prioritizing findings](../capabilities/system-security.md#prioritizing-security-findings). Also, a new section clarifying [the way that CVSS scores are calculated in Sigrid](../capabilities/system-security.md#context-and-meaning-of-cvss-security-metrics-from-asset-to-risk) and how they can be interpreted.
- **Security:** Clarified and added [third party findings options](../reference/analysis-scope-configuration.md#third-party-findings) in the scoping configuration page. Clarifications in the [technology support page](../reference/technology-support.md), e.g. added a [third party findings analyzer technology support table](../reference/technology-support.md#supported-security-analyzers).
- **Architecture Quality:** New [architecture quality](../capabilities/architecture-quality.md) options added, e.g. [grouping and annotating components](../capabilities/architecture-quality.md#grouping-and-annotating-components).
- **Documentation:** Fixed unclarities in the [self-service configuration](analysis-scope-configuration.md) page regarding component definitions and mapping test code when components are defined manually.

### August 28, 2023

- **Architecture Quality:** Sigrid can now identify and visualize dependencies that are considered undesirable. You can specify these dependencies in the [Sigrid configuration](analysis-scope-configuration.md#architecture-quality).
- **Configuration:** The React versus JavaScript configuration has been simplified, so that Sigrid's React analysis is now a superset of the JavaScript analysis. If you are using [self-service configuration](analysis-scope-configuration.md) these improvements are applied automatically, and there is no need to manually update the configuration.
  - Note: In case you formerly had both React and JavaScript in scope of Sigrid measurements and they were configured as separate technologies, then now you only the code together as part of JavaScript technology. This may have two effects for your maintainability metrics:
    - JavaScript volume in Person Months may have somewhat grown because different productivity factors between React and JavaScript are now equalized. The impact depends on the volume ratio React:JavaScript.
    - Call dependencies between React and JavaScript are now more accurate. Therefore you may seem more dependencies and this may result in a (slightly) lower module coupling score.
- **Command line options:** `--include` is added to the command line options of `sigridci.py`. `--exclude` already allowed you to remove specific folders / files from the upload. With the addition of `--include` you can now narrow down the uploaded folders / files even more by specifying the set of folders / files to include.

### August 9, 2023

- **Objectives:** It is now possible to define objectives for *all* Sigrid capabilities, not just for Maintainability and Open Source Health. To do this, navigate to your system's dashboard, locate your objectives, and hit the edit button.
- **Technology support:** Added support for the [Dart](https://dart.dev) programming language, which is commonly used for creating apps in Google's [Flutter](https://flutter.dev) framework.

### July 31, 2023

- **Scope configuration:** The `sigrid.yaml` configuration file format has been registered with [SchemaStore.org](https://www.schemastore.org/json/). This means that IDEs such as [Visual Studio Code](https://code.visualstudio.com) or [JetBrains IDEs](https://www.jetbrains.com) will now provide content assist and indicate errors when you edit Sigrid configuration files. This both gives a productivity boost and reduces errors, since you can act on thise feedback right away when editing these files.
- **User management:** It is now possible to copy another user's permissions when creating a new users. This is generally more convenient than having to create existing permissions for the new user.
- **Documentation:** In this documentation, every section now has a "link" icon. Clicking this icon will copy the link to that particular section to your clipboard. This allows you to quickly share or store deeplinks to the documentation.

### July 24, 2023

- **Scope configuration:** It is now possible to use [self-service scope configuration](analysis-scope-configuration.md) in combination with [multi-repo systems](../sigridci-integration/development-workflows.md#combining-multiple-repositories-into-a-single-sigrid-system). Previously you could use one of these features or the other, but not both. Refer to [the configuration documentation](analysis-scope-configuration#configuring-multi-repo-systems) on how to manage this configuration.
- **Open Source Health:** Sigrid can now scan Maven dependency report files in addition to POM files. Refer to the [Open Source Health documentation](../capabilities/osh-upload-instructions) for more information on how and when this can be used.
- **Technology support:** Sigrid now supports [X++ for Dynamics 365](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-language-reference).

### July 3, 2023

- **Open Source Health:** The [Python Poetry](https://python-poetry.org) dependency management tool is now supported by Sigrid. Refer to the [Open Source Health upload instructions](../capabilities/osh-upload-instructions) for more information.
- **Open Source Health:** When using Yarn, multiple versions for the same dependency would sometimes be reported. This has been changed so that only the version defined in `package.json` is reported by Sigrid.
- **User management:** Non-administrator users can now use the User Management page to see who "their" administrator is, which is helpful if they were not quite sure who to contact on their side (which is sometimes the case for very large portfolios).
- **Sigrid API:** It is now possible to [deactivate systems via the Sigrid API](../integrations/sigrid-api-documentation.md). Previously, this could only be done via the user interface.

### June 5, 2023

- **Architecture Quality:** Sigrid's Architecture Quality now matches technology support for maintainability, meaning that all 300+ technologies are now supported. You can find more information in our [technology support](technology-support.md) page.
- **On-boarding:** If Sigrid cannot detect the technologies during on-boarding, it would previously silently fail. This detection has been improved, so that these systems still appear in Sigrid.

### May 16, 2023

- **Security:** Sigrid now links to opencre.org, which is a content linking platform founded and built with a team at OWASP. Based on a Sigrid security finding, the user is taken to more information about the risk, about how to fix it, how to test for it, how to configure test tools, etc.
- **Code Explorer:** The Code Explorer is now always visible, even if there are no findings in the system. This is because many people use the Code Explorer to navigate the codebase, and this navigation is useful even without looking at findings.

### May 9, 2023

- **Portfolio dashboard:** System information has been added to the new dashboard, adding some more detail on top of the basic information displayed at the top of the page.
- **User management:** Sigrid users can now reset their own password. Previously, they had to ask either their administrator or someone at SIG support.

### May 2, 2023

- **Metadata:** In addition to the existing "division" and "supplier" metadata, a new "team" field has been introduced. This is useful for our largest clients, as this allows them to provide a team dashboard.
- **Upload Unpacker:** Self-service on-boarding is now also supported for clients that use SFTP uploads. Previously, self-service was only possible for clients using Sigrid CI. This will help to further streamline our on-boarding process for clients that are unable to use Sigrid CI due to technical limitations or security restrictions on their side.

### April 24, 2023

- **Sigrid API:** The new Sigrid goals can also be retrieved using the API.
- **Siemens Polarion integration:** We now support SBOM integration between Sigrid and Siemens Polarion. This applies to both the components/libraries/dependencies and the associated vulnerabilities.

### April 17, 2023

- **Portfolio/system dashboard:** The dashboards now display an indicator to show whether systems are using Sigrid CI. This information is also added to the filtering options, so you can easily determine which systems in your portfolio aren't using Sigrid CI yet.
- **Portfolio/system dashboard:** Similar to the above, an icon is shown if you use self-service scoping for the system (as opposed to using the standard configuration or a SIG-managed configuration).

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you 
may have after reading this documentation or when using Sigrid.
