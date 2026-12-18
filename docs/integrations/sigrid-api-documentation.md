Sigrid API documentation
========================

In addition to [Sigrid CI](../README.md), Sigrid also provides a more general-purpose REST API that you can use to obtain analysis results from Sigrid. This allows you to integrate data from Sigrid into your workflow. 

## General usage

- The Sigrid API base URL is `https://sigrid-says.com/rest/analysis-results/api/v1`. 
- Authentication for the Sigrid API uses the same [authentication tokens](../organization-integration/authentication-tokens.md) that are used by Sigrid CI. A [personal token](../organization-integration/authentication-tokens.md#personal-tokens) can access the same systems as the user who created it. A [group-level token](../organization-integration/authentication-tokens.md#group-level-tokens) can only access the system group it was created for (and everything below it), with the role that was given to the token. 
- You need to pass the authentication token to each request in the HTTP header `Authorization: Bearer {SIGRID_CI_TOKEN}`.
- All requests to Sigrid are rate-limited: at present **2500 per 5 minutes, per source IP address** are allowed. Requests that bring the total request count of the last 5 minutes over this limit will not be handled and get an HTTP 429 response.
- All **Sigrid CI analysis requests** are rate-limited as well. As analysis jobs typically take several minutes up to several hours, another type of rate limiting applies here. For every system, **initially (and maximum) 15 "tokens" are available**, each request consumes 1 token, and **once per 5 minutes new token is made available**. Analysis requests made when no tokens are available for the respective system will not be handled and get an HTTP 429 response.
- All end points will return HTTP status 401 if the token is invalid, or if the token is not authorized to access the portfolio and/or system.
- All end points return JSON and therefore return a Content-Type of `application/json`.
- Please use lower case when you format your api calls.


The following example shows how to call the Sigrid API using `curl`:

```
curl -H 'Authorization: Bearer {SIGRID_CI_TOKEN}' https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}
```

In the example, `{customer}` refers to your company's Sigrid account name (lower case), and `{SIGRID_CI_TOKEN}` refers to your authentication token. The `{customer}` or Sigrid account name is a text string like `acme` and is not a customer account like `john@acme.com`

### Including deactivated and/or excluded systems

In Sigrid's web-based user interface, several portfolio (customer) level dashboards by default 
hides deactivated systems and excluded systems. The filter panel on the right hand side provides 
two toggles to override this behavior:

<img src="../images/dashboard-toggles.png" width="150" />

A system can be deactivated, or excluded from dashboards, in the metadata settings page:

<img src="../images/metadata-deactivate.png" width="400" />

Sigrid's REST API mimics this behavior, as follows:
* All portfolio-level endpoints by default do not include deactivated nor excluded systems in 
  their responses.
* Deactivated systems can be included in the response by adding a boolean query parameter 
  `hideDeactivatedSystems` and set it to `false`, `no`, or `0`. For instance, `GET 
  /api/v1/maintainability/{customer}?hideDeactivatedSystems=false` includes deactivated systems 
  in the response.
* Excluded systems can be included in the response by adding a boolean query parameter
  `hideExcludedSystems` and set it to `false`, `no`, or `0`. For instance, `GET
  /api/v1/maintainability/{customer}?hideExcludedSystems=false` includes development-only systems
  in the response.

## Available end points

### Maintainability ratings

Maintainability ratings for a given customer are available via three endpoints:
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}`: system-level maintainability ratings for all systems of the given customer the current user has access to.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}/{system}`: system-level maintainability ratings for the given system of the given customer.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}/{system}?technologyStats=true`: adds per-technology information in addition to the overall system information.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}/{system}/components`: component-level maintainability ratings for the given system of the given customer.

The parameter `{customer}` refers to your Sigrid account name. 

<details markdown="1">
  <summary>Example response</summary>

```json
{
    "customer": "my-sigrid-account-name",
    "systems": [
        {
            "system": "my-system-name",
            "customer": "my-sigrid-account-name",
            "maintainability": 5.24,
            "maintainabilityDate": "2022-02-08",
            "allRatings": [
                {
                    "maintainability": 4.96,
                    "maintainabilityDate": "2022-02-06",
                    "componentIndependence": 2.922191130049036,
                    "componentEntanglement": 3.185432066401412,
                    "duplication": 3.8219019076088467,
                    "moduleCoupling": 3.7576658516974955,
                    "testCodeRatio": 1.3420540223995314,
                    "unitComplexity": 4.611590984421209,
                    "unitInterfacing": 2.139146638028358,
                    "unitSize": 3.9657948540316688,
                    "volumeInPersonMonths": 91.54868594563312,
                    "volumeInLoc": 68305
                }
            ]
        }
    ]
}
```

</details>

The top-level `maintainability` and `maintainabilityDate` refer to the *current* state of each system. The `allRatings` array contains a list of all *historic* measurements, which can be used for reporting or trend information.

### Maintainability delta quality

This end point allows you to retrieve the maintainability of only the new and/or changed code. This is the same information as you can find in Sigrid's [delta quality page](../capabilities/system-delta-quality.md). 

    `GET https://sigrid-says.com/rest/analysis-results/api/v1/delta-quality/{customer}/{system}?type=NEW_AND_CHANGED_CODE&startDate=2025-09-01&endDate=2025-10-01`

The end point requires 3 mandatory query parameters:

- `type` is one of `NEW_AND_CHANGED_CODE`, `NEW_CODE`, `CHANGED_CODE`, `REMOVED_CODE`. This matches the different tabs you see in Sigrid's delta quality page.
- `startDate` in `yyyy-mm-dd` format.
- `endDate` in `yyyy-mm-dd` format.

<details markdown="1">
  <summary>Example response</summary>

```json
{
  "systemRatingAtStart": 3.4809950112683796,
  "systemRatingAtEnd": 3.4793285702234433,
  "filesRatingAtEnd": 3.622633848690621,
  "snapshotDates": [
    "2025-09-01",
    "2025-10-01"
  ],
  "filesCount": 344,
  "filesVolumeInMonths": 22.76,
  "filesVolumeInLoc": 17134,
  "systemVolumeInMonthsAtStart": 345.47,
  "systemVolumeInLocAtStart": 252058,
  "systemVolumeInMonthsAtEnd": 301.75,
  "systemVolumeInLocAtEnd": 226443,
  "unitSize": {
    "systemRiskProfileAtStart": {
      "rating": 4.970784175990668,
      "lowRisk": 85.43280522831913,
      "moderateRisk": 13.812313260207082,
      "highRisk": 0.5804917719247658,
      "veryHighRisk": 0.1743897395490256
    },
    "filesRiskProfileAtStart": null,
    "filesRiskProfileAtEnd": {
      "rating": 4.866121898673264,
      "lowRisk": 82.55187138288026,
      "moderateRisk": 16.620470879524106,
      "highRisk": 0.827657737595626,
      "veryHighRisk": 0.0
    }
  },
  (...)
}
```

</details>

This response contains the following information, all of which can also be seen in Sigrid's delta quality page:

- `systemRatingAtStart`: The overall maintainability rating at the start of the period.
- `systemRatingAtEnd`: The overall maintainability rating at the end of the period.
- `filesRatingAtEnd`: The maintainability rating for *only the changes files* at the end of the period.
- `snapshotDates`: The dates of all analysis snapshots within the selected period, from the snapshot closest to `startDate` up to the snapshot closest to `endDate` (inclusive). This can be more than two dates if the system was analyzed multiple times during the period.
- `filesCount`: The number of files matched by the `type` query parameter, for example the number of new files when `type=NEW_CODE`.
- `filesVolumeInMonths` and `filesVolumeInLoc`: The volume of those files, in person months and lines of code respectively.
- `systemVolumeInMonthsAtStart` and `systemVolumeInLocAtStart`: The total system volume at the start of the period, in person months and lines of code respectively.
- `systemVolumeInMonthsAtEnd` and `systemVolumeInLocAtEnd`: The total system volume at the end of the period, in person months and lines of code respectively.
- In addition to the overall ratings, you will also get the following details for each system property:
  - `systemRiskProfileAtStart` contains the risk profile at the start of the period.
  - `filesRiskProfileAtEnd` contains the risk profile for *only the changes files* at the end of the period.

### Maintainability data

For reporting purposes, using the available [end points for maintainability ratings](#maintainability-ratings) is usually sufficient. However, some advanced use cases require the full Maintainability data, beyond just the ratings.

The end point `GET https://sigrid-says.com/rest/analysis-results/api/v1/maintainability/{customer}/{system}/raw?snapshotDate={snapshotDate}` will generate the *full* Maintainability analysis results, in JSON format. The `snapshotDate` query parameter is optional; it specifies the date of analysis to retrieve the latest maintainability results for the selected `{system}` (in the format of a localDate, e.g. "2025-01-01"). If no `snapshotDate` is supplied, the endpoint will return the latest/most recent maintainability analysis results for the given `{system}`. 

This end point is intended for system-to-system integration, where one of your own systems needs to process this data without relying on the Sigrid user interface.

### Maintainability refactoring candidates

Sigrid's Rest API provides several endpoints to get all refactoring candidates for each `systemProperty` under the maintainability model. For each system property, the URL path has the following structure:
* Refactoring Candidates: `GET https://sigrid-says.com/rest/analysis-results/api/v1/refactoring-candidates/{customer}/{system}/{systemProperty}?technology={technologyName}?count={findingsCount}`

The path parameters `{customer}` and `{system}` refer to your Sigrid account name and system ID respectively, while `{systemProperty}` refers to the name of the metric in the maintainability model, e.g. `unitSize`. 

Valid system property names:
- `duplication`
- `unitSize`
- `unitComplexity`
- `unitInterfacing`
- `moduleCoupling`
- `componentIndependence`
- `componentEntanglement`

The `technology` and `count` query parameters are optional; `technology` allows the user to specify a target technology to returning refactoring candidates of only that type, while `count` specifies the maximum number of refactoring candidates to return starting from highest priority as determined by Sigrid's analysis.

Reference our [technology support page](../reference/technology-support.md) for all currently valid technology names.

An example response leveraging the `GET https://sigrid-says.com/rest/analysis-results/api/v1/refactoring-candidates/{customer}/{system}/duplication?technology={technologyName}?count=1` endpoint would look like the following:

<details markdown="1">
  <summary>Example response</summary>

```json
{
  "refactoringCandidates": [
    {
      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "severity": "CRITICAL",
      "status": "FALSE_POSITIVE",
      "technology": "string",
      "snapshotDate": "2025-06-13",
      "sameComponent": true,
      "sameFile": true,
      "locations": [
        {
          "component": "string",
          "file": "string",
          "moduleId": 0,
          "startLine": 0,
          "endLine": 0
        }
      ]
    }
  ]
}
```

In the response, different types of refactoring candidates will have slightly different fields:

| Type                                 | Field                       | Description                                                                                              |
|--------------------------------------|-----------------------------|----------------------------------------------------------------------------------------------------------|
| **(all)**                            | `id`                        | Unique ID to identify the refactoring candidate.                                                         |
|                                      | `severity`                  | One of VERY_HIGH, HIGH, MEDIUM, LOW.                                                                     |
|                                      | `weight`                    | Relative priority of this finding in relation to the system property it covers.                          |
|                                      | `technology`                | Technology name, for example `java` or `csharp`.                                                         |
|                                      | `componentName`             | Name of the component in which the finding resides.                                                      |
|                                      | `status`                    | One of FALSE_POSITIVE, ACCEPTED, FIXEd, RAW, REFINED, WILL_FIX.                                          |
|                                      | `remark`                    | Optional remark(s) entered via the Sigrid user interface.                                                | 
| **Duplication**                      | `loc`                       | The number of duplicates lines.                                                                          |
|                                      | `sameFile`                  | True if the duplicate is within the same file.                                                           |
|                                      | `sameComponent`             | True if the duplicate is between files within the same component.                                        |
|                                      | `locations.filePath`        | Relative file path for the duplication occurrence.                                                       |
|                                      | `locations.startLine`       | First line in the file that is part of the duplicate occurrence.                                         |
|                                      | `locations.endLine`         | Last line in the file that is part of the duplicate occurrence.                                          |
| **Unit Size/Complexity/Interfacing** | `unit`                  | Name of the unit that is the topic of the finding.                                                       |
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |
|                                      | `startLine`                 | First line within the file that is part of the finding.                                                  |
|                                      | `endLine`                   | Last line within the file that is part of the finding.                                                   |
| **Unit Size**                        | `loc`                       | Lines of code within the unit, excluding comments.                                                       |
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |
| **Unit Complexity**                  | `mcCabe`                    | Decision points within the unit.                                                                         |
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |
| **Unit Interfacing**                 | `parameters`                | Number of parameters within the unit.                                                                    |
|                                      | `filePath`                  | Relative file path in which the finding resides.                                                         |
| **Module Coupling**                  | `loc`                       | Lines of code within the file, excluding comments.                                                       |
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |
|                                      | `fanIn`                     | Number of incoming dependencies originating from outside the file.                                       |
| **Component Independence**           | `loc`                       | Lines of code within the file, excluding comments.                                                       | 
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |
| **Component Entanglement**           | `componentEntanglementType` | One of CYCLIC_DEPENDENCY, INDIRECT_CYCLIC_DEPENDENCY, LAYER_BYPASSING_DEPENDENCY, COMMUNICATION_DENSITY. |
|                                      | `file`                  | Relative file path in which the finding resides.                                                         |

</details>

### Security and reliability findings

Sigrid's REST API provides two endpoints to get all open security or reliability findings for a system:
* Security findings: `GET https://sigrid-says.com/rest/analysis-results/api/v1/security-findings/{customer}/{system}?model={modelName}`
* Reliability findings: `GET https://sigrid-says.com/rest/analysis-results/api/v1/reliability-findings/{customer}/{system}?model={modelName}`

The path parameters `{customer}` and `{system}` refer to your Sigrid account name and system ID respectively. The `modelName` query parameter is optional;
it specifies the model used to determine the category or categories of each finding. If no `modelName` is given, the default model is used (that is: the OWASP
Top-10 for security, and the SIG Code Reliability Top-10 for reliability). 

Valid model names are:
- For security: `ow10` (OWASP Top-10, the default), `sigsec` (SIG Security), `5055sec` (ISO 5055 - Security), `c25` (CWE Top-25), `pci4` (PCI-DSS v4.0), `owasvs4c` (OWASP ASVS 4.0 Chapters), `owasvs4s` (OWASP ASVS 4.0 Sections), `lcnc10` (OWASP Low-Code/No-Code Top-10).
- For reliability: `sigrel` (SIG Code Reliability Top-10, the default) and `5055rel` (ISO 5055 - Reliability).

<details markdown="1">
  <summary>Example response</summary>

```json
[
    {
        "id": "00000000-0000-0000-0000-0000005d9c1e",
        "href": "https://sigrid-says.com/my-sigrid-account/my-system/-/sigrid-security/00000000-0000-0000-0000-0000005d9c1e",
        "firstSeenAnalysisDate": "2019-09-18",
        "lastSeenAnalysisDate": "2019-09-18",
        "firstSeenSnapshotDate": "2019-05-04",
        "lastSeenSnapshotDate": "2019-05-04",
        "filePath": "helloworld.py",
        "startLine": 12,
        "endLine": 23,
        "component": "frontend",
        "type": "",
        "cweId": "CWE-12345",
        "severity": "LOW",
        "impact": "LOW",
        "exploitability": "LOW",
        "severityScore": 2.0,
        "impactScore": 1.2,
        "exploitabilityScore": 0.8,
        "status": "FALSE_POSITIVE",
        "remark": "Test test test",
        "toolName": null,
        "isManualFinding": true,
        "isSeverityOverridden": true,
        "weaknessIds": [
            "CWE-12345"
        ],
        "categories": [
            "A1 Broken Access Control"
        ]
    }
]
```

</details>

Adding `?sarif=true` to the URL will return the same findings, but in SARIF format. You can use this option if you want to integrate Sigrid findings with other tools that require SARIF.

- `GET https://sigrid-says.com/rest/analysis-results/api/v1/security-findings/{customer}/{system}?sarif=true`

<details markdown="1">
  <summary>Example response</summary>

```json
{
  "version": "2.1.0",
  "runs": [
    {
      "tool": {
        "driver": {
          "name": "KICS",
          "fullDescription": {
            "text": "KICS via Sigrid"
          },
          "rules": [
            {
              "id": "fd54f200-402c-4333-a5a4-36ef6709af2f",
              "properties": {
                "tags": ["CWE-266"]
              }
            }
          ]
        }
      },
      "results": [
        {
          "ruleId": "fd54f200-402c-4333-a5a4-36ef6709af2f",
          "level": "error",
          "message": {
            "text": "Missing User Instruction"
          },
          "locations": [
            {
              "physicalLocation": {
                "artifactLocation": {
                  "uri": "Dockerfile"
                },
                "region": {
                  "startLine": 1,
                  "endLine": 0
                }
              }
            }
          ],
          "fingerprints": {
            "sigFingerprint/v1": "fingerprint-id-for-this-finding"
          },
          "hostedViewerUri": "https://sigrid-says.com/example-url-for-this-finding",
          "properties": {
            "tags": ["A4 Insecure Design"],
            "severity": "HIGH",
            "status": "RAW"
          }
        }
      ]
    }
  ]
}
```

</details>

### Security ratings

You can obtain the security ratings, which are also available via Sigrid's portfolio and system dashboards,
using the following end point:

- `GET https://sigrid-says.com/rest/analysis-results/api/v1/model-ratings/{customer}?feature=SECURITY`

The response includes the security ratings for all systems in your portfolio:

<details markdown="1">
  <summary>Example response</summary>

```json
[
   {
      "id": "ow10",
      "name": "OWASP Top 10 (2021)",
      "metadata": {
         "key": "2025",
         "modelVersion": "2025_security_sig"
      },
      "feature": "SECURITY",
      "systemName": "mysystem",
      "adherenceScore": 0.72,
      "rating": 3.5,
      "categories": [
         {
            "id": "a4",
            "name": "A4 Insecure Design",
            "adherenceScore": 0.5,
            "maxSeverity": "MEDIUM"
         }
      ]
   }
]
```
</details>

The example above returns the security ratings for all systems in your portfolio. If you are only interested in the security ratings for a specific system, you can use the system-level end point:

- `GET https://sigrid-says.com/rest/analysis-results/api/v1/model-ratings/{customer}/{system}?feature=SECURITY`

Both the portfolio-level and system-level end point return the *current* security ratings by default. If you want to obtain the security ratings for a specific moment in time, you can add the query parameter `endDate=yyyy-mm-dd`, for example `endDate=2025-07-01`.

### Open Source Health findings and ratings

A list of all third-party open source dependencies is available using the following endpoints:
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/osh-findings/{customer}` for your full portfolio of applications;
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/osh-findings/{customer}/{system}` for a single application.  

The endpoints will include [Open Source Health Quality Model](../reference/quality-model-documents/open-source-health.html) ratings where available. 
The path parameter `{customer}` and `{system}` refer to your Sigrid account name and system ID respectively.

The response format is based on the CycloneDX (version 1.6) format for an [SBOM (software bill of materials)](https://en.wikipedia.org/wiki/Software_bill_of_materials). 

<details markdown="1">
  <summary>Example response for a single system</summary>

Mimetype: `application/vnd.cyclonedx+json`

```json
{
    "bomFormat": "CycloneDX",
    "specVersion": "1.6",
    "version": 1,
    "metadata": {
        "timestamp": "2022-03-17T09:58:34Z",
        "tools" : {
            "components" : [
              {
                "type" : "application",
                "manufacturer" : {
                  "name" : "Software Improvement Group"
                },
                "name" : "Sigrid",
                "version" : "2026",
                "externalReferences" : [
                  {
                    "type" : "other",
                    "url" : "https://sigrid-says.com/my-sigrid-account-name/my-system-id/-/open-source-health"
                  }
                ]
              }
          ]
    },

        "properties" : [
          {
            "name" : "sigrid:ratings:system",
            "value" : "3.89"
          },
          {
            "name" : "sigrid:ratings:vulnerability",
            "value" : "3.2976190476190474"
          },
          {
            "name" : "sigrid:ratings:licenses",
            "value" : "5.5"
          },
          {
            "name" : "sigrid:ratings:freshness",
            "value" : "1.4174311926605505"
          },
          {
            "name" : "sigrid:ratings:management",
            "value" : "3.189908256880734"
          },
          {
            "name" : "sigrid:ratings:activity",
            "value" : "1.3944954128440368"
          }
        ]
    },
    "components": [
        {
            "group": "",
            "name": "yui",
            "version": "2.8.0r4",
            "purl": "pkg:npm/yui@2.8.0r4",
            "properties" : [
                {
                    "name" : "sigrid:risk:freshness",
                    "value" : "HIGH"
                }
            ],
            "type": "library",
            "bom-ref": "pkg:npm/yui@2.8.0r4",
            "evidence" : {
                "occurrences" : [
                    {
                        "location" : "foo/package.json"
                    }
                ]
            }
        }
    ],
    "vulnerabilities": [
        {
            "id": "CVE-2010-4710",
            "ratings": [
                {
                    "score": 4.3,
                    "severity": "medium",
                    "method": "CVSSv2"
                }
            ],
            "description": "Cross-site Scripting",
            "affects" : [
                {
                    "ref" : "pkg:npm/yui@2.8.0r4"
                }
            ]
        }
    ]
}
```
</details>

The `properties` of the root is an array of name/value pairs.
It contains up to 6 items, as detailed in the table below. Note that the value of 
a property can never be `null` according to the CycloneDX specification. Consequently, 
if Sigrid cannot determine the value of a property for whatever reason, it is simply 
missing from the `properties` array.

| Name                           | Description                                              |
|--------------------------------|----------------------------------------------------------|
| `sigrid:ratings:system`        | System Open Source Health Quality model rating           |
| `sigrid:ratings:vulnerability` | Vulnerability Open Source Health Quality model rating    |
| `sigrid:ratings:licenses`      | Licenses Open Source Health Quality model rating         |
| `sigrid:ratings:freshness`     | Freshness Open Source Health Quality model rating        |        
| `sigrid:ratings:management`    | Management Open Source Health Quality model rating       |
| `sigrid:ratings:activity`      | Activity Open Source Health Quality model rating         |


#### Vulnerable libraries in Open Source Health

Additionally, it is possible to filter only vulnerable/non vulnerable dependencies using the aforementioned endpoint as such:
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/osh-findings/{customer}?vulnerable=<choose one of true or false according to the explanation below>`: get all third-party libraries for all systems the current user has access to for the given customer.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/osh-findings/{customer}/{system}?vulnerable=<choose one of true or false according to the explanation below>`: get all third-party libraries for the given system and customer.

The `vulnerable` URL query parameter is optional and defaults to `false`. The meaning is as follows:
- `?vulnerable=false` or no query parameter: the endpoint returns the full list of third-party libraries detected by Sigrid for the given customer/system(s), including lists of known vulnerabilities per library if any. 
- `?vulnerable=true`: the endpoint returns only those third-party libraries detected by Sigrid for the given customer/system(s) that have at least one known vulnerability. 

The endpoint that returns third-party vulnerabilities for all systems for the given customer returns an array of SBOMs, one for each system as follows:

```
{
    "customer" : "sig",
    "exportDate" : "2022-07-12",
    "systems" : [ {
        "customerName" : "sig",
        "systemName" : "bch",
        "sbom" : {
            ...                   // Same as the response format in the single-system case
        }
    ]
}
```

The `properties` member of elements of the `components` array is an array of name/value pairs. Currently, this array
may have up to 12 items, as detailed in the table below. Similar to above, if Sigrid cannot determine
the value of a property it will be missing from the array.

| Name                        | Description                                                                      |
|-----------------------------|----------------------------------------------------------------------------------|
| `sigrid:risk:vulnerability` | Vulnerability risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`)          |
| `sigrid:risk:legal`         | Legal (license) risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`)        |
| `sigrid:risk:freshness`     | Freshness risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`)              |
| `sigrid:risk:activity`      | Activity risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`)               |        
| `sigrid:risk:stability`     | Stability risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`)                          |
| `sigrid:risk:management`    | Dependency management risk (one of `NONE`, `LOW`, `MEDIUM`, `HIGH`)              |
| `sigrid:releaseDate`        | Release date of the detected version (ISO 8601: YYYY-MM-DD)                      |
| `sigrid:next:version`       | Version number of the next version                                               |
| `sigrid:next:releaseDate`   | Release date of the next version (ISO 8601: YYYY-MM-DD)                          |
| `sigrid:latest:version`     | Version number of the latest version                                             |
| `sigrid:latest:releaseDate` | Release date of the latest version (ISO 8601: YYYY-MM-DD)                        |
| `sigrid:transitive`         | Indicates whether the dependency is transitive or not (`TRANSITIVE` or `DIRECT`) |

More information on the SBOM format and the various fields is available from the [CycloneDX SBOM specification](https://github.com/CycloneDX/specification).

### Editing findings

You can edit a finding's status and remark by using the following end point:

- `PATCH https://sigrid-says.com/rest/analysis-results/api/v1/findings/{customer}/{system}/{id}`

In addition to the `customer` and `system` path parameters, this end point also requires the finding ID. You can obtain
this ID from either the Sigrid user interface or from one of the end points that return findings. This end point can
be used for all types of findings that are shown in Sigrid's [Code Explorer](../capabilities/system-code-explorer.md).
In other words: The same end point is used to edit maintainability findings and security findings.

This end point requires a request body with `Content-Type: application/merge-patch+json`. The request body can contain the
following fields:

```json
{
  "status": "RAW",
  "remark": "Add notes or comments for this finding."
}
```

The `status` field is an enum. The possible values depend on the type of finding:

| Finding status   | Maintainability findings | Security findings | Reliability findings |
|------------------|--------------------------|-------------------|----------------------|
| `RAW`            | ✅                        | ✅                 | ✅                    |
| `REFINED`        | ❌                        | ✅                 | ✅                    |
| `WILL_FIX`       | ✅                        | ✅                 | ✅                    |
| `FIXED`          | ❌                        | ✅                 | ✅                    |
| `ACCEPTED`       | ✅                        | ✅                 | ✅                    |
| `FALSE_POSITIVE` | ❌                        | ✅                 | ✅                    |

These values correspond to the finding status you see in the Sigrid user interface.

For security and reliability findings, you can also update the severity, impact, and exploitability of a finding. These
fields are part of the same request body:

```json
{
  "severity": "HIGH",
  "impact": "HIGH",
  "exploitability": "MEDIUM"
}
```

Each of these fields accepts the following values, listed from most to least severe:

- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFORMATION`

When you update the severity, impact, or exploitability, you must send all three values in the same request. Do not send
only one or two of them.

All of the fields in the request body are optional. If you do not specify a field, the finding will retain its
existing value for that field. If you want to explicitly clear a field, you can set it to `null`. The exception is
severity, impact, and exploitability, which are always updated as a group, as described above.

This end point returns HTTP status 204 upon success, there is no response body.

### Architecture Quality ratings

Arcitecture quality ratings for a given customer are available via two endpoints:
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/architecture-quality/{customer}`: get architecture quality ratings for all systems of the given customer the current user has access to.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/architecture-quality/{customer}/{system}`: get architecture quality ratings of the given system of the given customer.

The path parameters `{customer}` and `{system}` refer to your Sigrid account name and system ID respectively.

By default, these end points return the current architecture ratings. You can add an optional query parameter `endDate` to control the time period. For example, adding `?endDate=2026-02-01` will make the end point return the latest architecture ratings as of February 1, 2026. You would typically use this option for reporting purposes.

<details markdown="1">
  <summary>Example system-level response format</summary>

The response format of the system-level endpoint is as follows:

```json
{
  "customer" : "my-sigrid-account-name",
  "system" : "my-system-name",
  "snapshotDate" : "2022-01-31",
  "analysisDate" : "2022-02-28",
  "modelVersion" : "1.4",
  "ratings" : {
    "architecture" : 3.84,
    "subcharacteristics" : {
      "dataAccess" : 3.5,
      "technologyStack" : 4.18,
      "evolution" : 3.71,
      "communication" : 3.83,
      "structure" : 4.07,
      "knowledge" : 3.74
    },
    "systemProperties" : {
      "componentCoupling" : 2.86,
      "codeReuse" : 5.38,
      "knowledgeDistribution" : 3.24,
      "boundedEvolution" : 4.21,
      "componentFreshness" : 4.23,
      "communicationCentralization" : 3.18,
      "technologyPrevalence" : 4.18,
      "codeBreakdown" : 3.27,
      "componentCohesion" : 4.46,
      "dataCoupling" : 3.5
    }
  }
}
```
</details>

The customer-level endpoint retuns an array with each element identical to the system-level response.

### Architecture Quality data

For reporting purposes, using the [end point for architecture quality ratings](#architecture-quality-ratings) is usually sufficient. However, some advanced use cases require the full Architecture Quality data, beyond just the ratings.

The end point `GET https://sigrid-says.com/rest/analysis-results/api/v1/architecture-quality/{customer}/{system}/raw` will generate the *full* Architecture Quality analysis results, in JSON format. This end point is intended for system-to-system integration, where one of your own systems needs to process this data without relying on the Sigrid user interface.

By default, this end point returns the current architecture graph. You can add an optional query parameter `endDate` to control the time period. For example, adding `?endDate=2026-02-01` will make the end point return the architecture graph as of February 1, 2026.

This end point will return the "raw" architecture graph, which is documented in the [Architecture Quality documentation](../reference/aq-json-export-format.md).

### System metadata

System metadata can be viewed and updated using the following three endpoints:
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/system-metadata/{customer}/{system}`: get metadata of the given system of the given customer.
- `GET https://sigrid-says.com/rest/analysis-results/api/v1/system-metadata/{customer}`: get metadata of all systems of the given customer.
- `PATCH https://sigrid-says.com/rest/analysis-results/api/v1/system-metadata/{customer}/{system}`: update metadata of the given system of the given customer.

The path parameters `{customer}` and `{system}` refer to your Sigrid account name and system ID respectively.

<details markdown="1">
  <summary>Example system-level `GET` and `PATCH` response format</summary>

The response format of both system-level endpoints (`GET` and `PATCH`) is as follows:

```json
{
  "displayName" : "User-friendly system name",
  "divisionName" : "Division name",
  "teamNames" : [ "My Team" ],
  "supplierNames" : [ "Supplier 1", "Supplier 2" ],
  "lifecyclePhase" : "EOL",
  "inProductionSince" : 2012,
  "businessCriticality" : "HIGH",
  "targetIndustry" : "ICD9530",
  "deploymentType" : "PUBLIC_FACING",
  "applicationType" : "ANALYTICAL",
  "softwareDistributionStrategy": "DISTRIBUTED",
  "remark" : "A remark",
  "externalID" : "ab12345",
  "isDevelopmentOnly" : false,
  "mainTechnology": "java",
  "technologyCategory": "MODERN_GENERAL_PURPOSE"
}
```

</details>

<details markdown="1">
  <summary>Example customer-level response</summary>

The response format of the customer-level endpoint (`GET https://sigrid-says.com/rest/analysis-results/api/v1/system-metadata/{customer}`) is as follows:

```json
[
  {
    "customerName": "foo",
    "systemName": "bar",
    "displayName" : "User-friendly system name",
    "divisionName" : "Division name",
    "teamNames" : [ "My Team" ],
    "supplierNames" : [ "Supplier 1", "Supplier 2" ],
    "lifecyclePhase" : "EOL",
    "inProductionSince" : 2012,
    "businessCriticality" : "HIGH",
    "targetIndustry" : "ICD9530",
    "deploymentType" : "PUBLIC_FACING",
    "applicationType" : "ANALYTICAL",
    "softwareDistributionStrategy": "DISTRIBUTED",
    "remark" : "A remark",
    "externalID" : "ab12345",
    "isDevelopmentOnly" : false,
    "mainTechnology": "java",
    "technologyCategory": "MODERN_GENERAL_PURPOSE"
  }
]
```

</details>

All properties can be null except for `supplierNames` and `teamNames` (which are always an array, but possibly empty), and `isDevelopmentOnly` (which is always true or false).

For the `PATCH` endpoint, please take the following into account:
- Only users with admin rights are allowed to change metadata.
- A `PATCH` endpoint requires a body as well as a `Content-Type` header. This is best illustrated with the example below.
- The `Content-Type` header needs to be set to `application/merge-patch+json` or `application/json`. The former is the official one, the latter behaves exactly the same.
- While it is possible to set `mainTechnology`, it will be overwritten automatically the next time
  the system is published. In addition, it has to be a known technology name (see the leftmost
  column in the list of [supported technologies](../reference/technology-support.md)).

```shell
$ curl 'https://sigrid-says.com/rest/analysis-results/api/v1/system-metadata/{customer}/{system}' -X PATCH \
    -H 'Content-Type: application/merge-patch+json' \
    -H 'Authorization: Bearer {SIGRID_CI_TOKEN}' \
    -d '{
  "supplierNames" : [ "Supplier 1" ],
  "remark" : null,
}'
```

This example request _replaces_ the list of supplier names with the list consisting of one single supplier name (`Supplier 1`). It also _removes_ the remark. Next to this, it
leaves all metadata as-is. For instance, if the external ID before executing this request is `ab12345`, after this request it still is. 

#### Metadata fields

The metadata fields are described by the following table. Note that the setting for `deploymentType` is used to assess impact of security findings.

| Path                           | Type      | Description                                                                                                                                                                             |
|--------------------------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `displayName`                  | `String`  | The display name of the system. Must be between 0 and 60 characters. Can contain blanks: true                                                                                           |
| `externalDisplayName`          | `String`  | The external display name of the system. Must be between 0 and 60 characters. Can contain blanks: true                                                                                  |
| `divisionName`                 | `String`  | The name of the division this system belongs to. Must be between 0 and 60 characters. Can contain blanks: true                                                                          |
| `supplierNames`                | `Array`   | Array of the names of the suppliers for this system                                                                                                                                     |
| `teamNames`                    | `Array`   | Array of the names of the teams maintaining this system                                                                                                                                 |
| `inProductionSince`            | `Number`  | The year the system went into production. Cannot be later than the current year, must be at least 1960                                                                                  |
| `businessCriticality`          | `String`  | Importance of the system in terms of the effects of it not being available on the user's business. Must match any of the following values (case-sensitive): CRITICAL, HIGH, MEDIUM, LOW |
| `lifecyclePhase`               | `String`  | The phase of its lifecycle the system is in. Must be an industry identifier from the table of lifecycle phase identifiers below (case-sensitive)                                        |
| `targetIndustry`               | `String`  | The industry in which the system is normally used. Must be an industry identifier from the table of target industry identifiers below (case-sensitive)                                  |
| `deploymentType`               | `String`  | The way in which the system is typically deployed. Must be an industry identifier from the table of deployment types below (case-sensitive)                                             |
| `applicationType`              | `String`  | The type of the system. Must be an industry identifier from the table of application types below (case-sensitive)                                                                       |
| `softwareDistributionStrategy` | `String`  | The type of the software distribution strategy. Must be one of the distribution strategy identifiers from the table below (case-sensitive)                                              |
| `mainTechnology`               | `String`  | (Read-only) The main technology of the system. Must be a [supported technology](../reference/technology-support.md))                                                                    |
| `technologyCategory`           | `String`  | (Read-only) The category of the main technology <br/><br/>of the system. Must be a technology category from the table of technology categories (case-sensitive)                         |
| `isDevelopmentOnly`            | `Boolean` | If true, the system is not shown as part of customer's portfolio, in the UI this is known as the "Excluded from dashboards" toggle                                                      |
| `remark`                       | `String`  | Remark(s) about the system as (possibly empty) free-format text. Must be between 0 and 300 characters. Can contain blanks: true                                                         |
| `externalID`                   | `String`  | Allow customers to record an external identifier for a system. free-format text. Must be between 0 and 60 characters. Can contain blanks: true                                          |

Metadata fields marked as read-only can be updated using the `PATCH` endpoint, but the new value will be overwritten the next time the system is published.

The specific set of values that are allowed for each field can be found in the respective section on the [system metadata fields and allowed values](../organization-integration/metadata.md#system-metadata-fields-and-corresponding-allowed-values) on the system metadata page.

### Portfolio metadata

Portfolio metadata belongs to your whole portfolio, instead of to a single system. For now this is only the display name.

`GET https://sigrid-says.com/rest/analysis-results/api/v1/portfolio-metadata/{customer}`: get the metadata of the portfolio of the given customer.

The path parameter `{customer}` refers to your Sigrid account name.

```json
{
  "displayName" : "Software Improvement Group"
}
```

The display name is the one set on the portfolio metadata page in Sigrid. If no display name was set, it is your capitalized customer name.

### System lifecycle management

Sigrid allows you to deactivate a given system.

The endpoint that enables such deactivation is:

`PATCH https://sigrid-says.com/rest/analysis-results/api/v1/systems/{customer}/{system}`: enables setting the deactivation date for a system as the instant when this endpoint was called.

The request format is:

```json
{"deactivateNow": <deactivate_now>}
```

where the placeholder, `<deactivate_now>` can assume the following values:

`{"deactivateNow": false}` : when setting the boolean value `deactivateNow` to false, the system will be viewed by Sigrid as being active, so, setting this value to false effectively marks a system as active and re-activates a previously deactivated system;

`{"deactivateNow": true}` : when this value is true, the deactivation date for the system will be set using `Instant.now()` representing the current instant when the endpoint was called. This effectively deactivates a system from the moment the endpoint was called;

The response format on a successful request is, as an example, for SIG's `bch` system:

```json
{
    "name": "bch",
    "deactivationDate": "2017-12-03T00:00:00Z"
}
```

If the request body is not in the expected format, the returned response status will be: `400 BAD REQUEST`.

### System and portfolio objectives

Sigrid allows you to define quality objectives: either per system, or as 
portfolio-wide objectives that apply to all systems that match certain conditions.
Defining quality objectives helps to set some realistic and feasible expectations, 
considering both the system's business context and its current technical state. 
For instance, typically business-critical systems using modern technologies require more ambitious 
targets than legacy systems.

<img src="../images/sigrid-objectives.png" width="500" />

Once you have defined quality objectives in Sigrid, you can [use these targets in Sigrid CI](../reference/client-script-usage.md#defining-quality-targets). 

In addition to Sigrid and Sigrid CI, you can also use the API to retrieve objectives.

#### Retrieving portfolio objectives

    GET https://sigrid-says.com/rest/analysis-results/api/v1/objectives/{customer}
    
This returns a response containing the portfolio-level objectives defined
for the given portfolio, including their conditions. The response looks like the following:

<details markdown="1">
  <summary>Example portfolio-level objectives response</summary>

The response format of the portfolio-level endpoint (`GET https://sigrid-says.
com/rest/analysis-results/api/v1/objectives/{customer}`) is as follows:

```json
{
  "objectives": [
    {
      "id": 5,
      "conditions": {
        "businessCriticality": [
          "LOW", "MEDIUM"
        ],
        "deploymentType": [
          "INTERNAL"
        ]
      },
      "objective": {
        "target": 0.5,
        "level": "PORTFOLIO",
        "type": "TEST_CODE_RATIO",
        "feature": "MAINTAINABILITY"
      },
      "remark": "Test code ratio is 50% - this is acceptable for low or medium-criticality,internal systems."
    }
  ]
}
```

</details>

#### Retrieving objectives for a system

    GET https://sigrid-says.com/rest/analysis-results/api/v1/objectives/{customer}/{system}/config
    
This end point returns the following response structure:

    {
      "MAINTAINABILITY": 4.0,
      "NEW_CODE_QUALITY": 3.5,
      "OSH_MAX_SEVERITY": "LOW",
      "TEST_CODE_RATIO": 0.8
    }

See the section on [defining and editing system objectives](#defining-and-editing-system-objectives) for a list of all possible objectives types.

Systems always have a single target per objective type. If you define multiple overlapping objectives, 
precedence rules are applied to determine which objective "wins" and gets to decide the target for
that system:

- System-level objectives have precedence over portfolio-level objectives.
- If the metadata of a system matches more than one portfolio objective of the same type, the portfolio objective with the strictest target "wins". 

This particular endpoint returns the target based on these precedence rules. The endpoint does not
explain *why* that target exists. Use the [objectives status end point](#retrieving-objectives-status)
to obtain more information on which objectives are applied to a system.

#### Defining and editing system objectives

    PUT https://sigrid-says.com/rest/analysis-results/api/v1/objectives/{customer}/{system}
    
The `PUT` endpoint can be used to create a new system-level objective, or edit an existing one. 
It takes a request body with the following structure:

```json
{
  "type": "TEST_CODE_RATIO",
  "target": 0.7
}
```

| Type                                                | Description                                                                                             |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| **Regular objectives**                              |
| `MAINTAINABILITY`                                   | Overall maintainability rating, between 0.5 and 5.5 stars (inclusive).                                                           |
| `TEST_CODE_RATIO`                                   | Test code ratio. Positive decimal number, e.g. 0.7 sets a target of 70%                                 |
| `ARCHITECTURE_QUALITY`                              | Overall architecture quality rating, between 0.5 and 5.5 stars (inclusive).                                                           |
| `OSH_MAX_SEVERITY`                                  | Highest allowed severity of known vulnerabilities. One of: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `OSH_MAX_FRESHNESS_RISK`                            | Highest allowed freshness risk. One of: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`.                    | 
| `OSH_MAX_LICENSE_RISK`                              | Highest allowed license risk. One of: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`.                      |
| `SECURITY_MAX_SEVERITY`                             | Highest allowed severity of security findings. One of: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`.     |
| `RELIABILITY_MAX_SEVERITY`                          | Highest allowed severity of reliability findings. One of: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`.  |
| **Detailed objectives**                             | Star ratings, between 0.5 and 5.5 (inclusive).                                                          |
| `MAINTAINABILITY_VOLUME`                            |
| `MAINTAINABILITY_DUPLICATION`                       |
| `MAINTAINABILITY_UNIT_SIZE`                         |
| `MAINTAINABILITY_UNIT_COMPLEXITY`                   |
| `MAINTAINABILITY_UNIT_INTERFACING`                  |
| `MAINTAINABILITY_MODULE_COUPLING`                   |
| `MAINTAINABILITY_COMPONENT_INDEPENDENCE`            |
| `MAINTAINABILITY_COMPONENT_ENTANGLEMENT`            |
| `ARCHITECTURE_QUALITY_CODE_BREAKDOWN`               |
| `ARCHITECTURE_QUALITY_COMPONENT_COUPLING`           |
| `ARCHITECTURE_QUALITY_COMPONENT_ADJACENCY`          |
| `ARCHITECTURE_QUALITY_COMPONENT_COHESION`           |
| `ARCHITECTURE_QUALITY_COMMUNICATION_CENTRALIZATION` |
| `ARCHITECTURE_QUALITY_DATA_COUPLING`                |
| `ARCHITECTURE_QUALITY_BOUNDED_EVOLUTION`            |
| `ARCHITECTURE_QUALITY_KNOWLEDGE_DISTRIBUTION`       |
| `ARCHITECTURE_QUALITY_COMPONENT_FRESHNESS`          |

The endpoint returns the objective that was just created or modified.

#### Deleting system objectives

    DELETE https://sigrid-says.com/rest/analysis-results/api/v1/objectives/{customer}/{system}/{type}
    
This will delete the _system_ objective of the given type, using the type names 
from the above table. For instance:

```
DELETE https://sigrid-says.com/rest/analysis-results/api/v1/objectives/{customer}/{system}
/TEST_CODE_RATIO
```

This would delete the system-level test code ratio objective, if it exists at the system level, and 
return 204. In case the objective does not exist at the system level, the endpoint returns 404. 

#### Retrieving objectives status

    GET https://sigrid-says.com/rest/analysis-results/api/v1/objectives-evaluation/{customer}?startDate={start}&endDate={end}
    
This will return the current objectives status and delta for all systems in your portfolio, for the specified time period. The `startDate` and `endDate` parameters accept dates in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601), for example 2024-05-17. 

This end point returns the following response:

<details markdown="1">
  <summary>Example objectives status response</summary>

```json
{
  "systems": [
    {
      "systemName": "my-example-system",
      "objectives": [
        {
          "type": "OSH_MAX_LICENSE_RISK",
          "feature": "OPEN_SOURCE_HEALTH",
          "target": "LOW",
          "targetMetAtStart": "NOT_MET",
          "targetMetAtEnd": "NOT_MET",
          "delta": "SIMILAR",
          "stateAtEnd": "MEDIUM",
          "level": "PORTFOLIO",
          "parentId": 16
        },
        {
          "type": "ARCHITECTURE_QUALITY",
          "feature": "ARCHITECTURE_QUALITY",
          "target": 4.0,
          "targetMetAtStart": "NOT_MET",
          "targetMetAtEnd": "NOT_MET",
          "delta": "DETERIORATING",
          "stateAtEnd": 3.68909,
          "level": "SYSTEM"
        }
      ]
    }
  ]
}
```

</details>

The response contains every system in your portfolio, with each system containing all objectives that apply to that system. The objectives follow the same precedence rules as in Sigrid, so only objectives with conditions that match the metadata of the system are included in the result.

Within each objective, the `parentId` refers to the ID of a portfolio objective, which you can obtain with the [portfolio objectives end point](#retrieving-portfolio-objectives). If the objective does not have a `parentId`, it means it's a system objective.

- Possible values for the `level` field are `PORTFOLIO` or `SYSTEM`.
- Possible values for the `targetMetAtStart` and `targetMetAtEnd` fields are `MET`, `UNMET`, and `UNKNOWN`.
- Possible values for the `delta` field are `IMPROVING`, `DETERIORATING`, `SIMILAR`, and `null` (if there is no delta).

For advanced reporting use cases, you can combine the information from this end point with other end points: Combining the objective status with the [portfolio objectives](#retrieving-portfolio-objectives) allows you to replicate Sigrid's objectives dashboard in your report. You can also combine this with [metadata](#system-metadata) to provide additional drill-down information, for example for specific teams or divisions.

### Removing subsystems

The Sigrid CI script only adds subsystems, they will never disappear by themselves. If you want to remove a subsystem, users with the administrator role can do so via the API, as can users with the owner role for the systems in their scope.

```
POST https://sigrid-says.com/rest/inboundresults/sig/{customer}/{system}/ci/subsystems:batch-delete/v1
```

The body of the request is a list of Unix paths that you want to remove from the system.

```json
    {"names": ["path1", "path2"]}
```

The following example shows a complete `curl` commmand that will remove the two sub-systems:

```bash
curl --header 'Authorization: Bearer ${SIGRID_PERSONAL_TOKEN}' -X POST https://sigrid-says.com/rest/inboundresults/sig/{customer}/{system}/ci/subsystems:batch-delete/v1 -H 'Content-Type: application/json' --data '{ "names" : ["path1", "path2"] }'
```

A new analysis will run for your system and the results will be available in the Sigrid UI and API once the analysis is complete.

### Sigrid licenses

Sigrid consists of multiple "licenses". For example, to use the Open Source Health feature, you need the corresponding license. This end point allow you to programmatically check your Sigrid licenses.

    GET https://sigrid-says.com/rest/analysis-results/api/v1/licenses/{customer}

This end point returns the following response:

```json
{
  "customer": "example",
  "licenses": ["MAINTAINABILITY", "ARCHITECTURE_QUALITY", "OPEN_SOURCE_HEALTH", "SECURITY", "RELIABILITY"]
}
```

If you're a typical Sigrid user, you probably already know which licenses you have and therefore probably don't need this end point. However, if you have access to *multiple* Sigrid accounts, you can use this end point to programmatically obtain the licenses for each one.

## User management

In addition to the general usage of the Sigrid API, users also can also perform user management tasks via the API as an alternative to doing these tasks within the web-based user interface of Sigrid itself. 
This allows Sigrid administrators to better construct automated processes for managing the access to systems for their users.

### Creating users

Administrators can use the API to create users in Sigrid. This is suitable for situations where you want to fully automate Sigrid user management based on your internal address book, without needing to rely on Sigrid's user interface for user management. To create a user, you can use the following end point:

    POST https://sigrid-says.com/rest/auth/api/user-management/{customer}/users

The end point requires the following request body:

```json
{
  "userInfo": {
    "firstName": "string",
    "lastName": "string",
    "emailAddress": "string"
  },
  "isSSO": true
}
```

### Deleting users

Administrators can use the following end point to remove users from a portfolio, without needing to use the user interface. If the user only belongs to this portfolio the user is deleted from Sigrid. If the user also belongs to other portfolios, the user is only detached from this portfolio:

    DELETE https://sigrid-says.com/rest/auth/api/user-management/{customer}/users/{userId}

### Managing user permissions

A number of endpoints are available that make managing existing users within the portfolio easier:

- `GET https://sigrid-says.com/rest/auth/api/user-management/{customer}/users`: Returns a list all users within a portfolio
- `GET https://sigrid-says.com/rest/auth/api/user-management/{customer}/users/{userId}`: Returns a user based on their unique identifier
- `PUT https://sigrid-says.com/rest/auth/api/user-management/{customer}/users/{userID}/permissions`: Updates the permissions granted to a specific user. __Deprecated:__ use the [system group endpoints](#managing-system-group-permissions) instead.

The path parameters `{customer}` and `{userID}` refer to your Sigrid account name and a unique user ID respectively.

The response format upon successful request of a single user looks like the following:

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "firstName": "string",
  "lastName": "string",
  "email": "string",
  "role": "USER",
  "isAdmin": false,
  "lastLoginAt": "2024-03-07T16:54:33.438Z"
}
```

The `role` field is `ADMIN` or `USER`. The deprecated `MAINTAINER` role is only returned while the legacy permission model is active. Access to systems is no longer part of the user: it is granted through [system groups](#managing-system-group-permissions), and the `PUT .../users/{userID}/permissions` endpoint is deprecated. The deprecated `systems` and `accessToAll` fields are only present while the legacy permission model is active.

For more information, see the detailed section on [user management in Sigrid.](../organization-integration/usermanagement.md)

### Managing authorization group permissions

In addition to managing individual user permissions within the portfolio, authorization group permissions can also be managed via the API. This allows for bulk editing of permissions users inherit based on their authorization group membership, as well as the set of users that are part of a specified group. 

Administrators have the ability to Create and Delete user groups via the following endpoints:
- `POST https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups`: Creates a new user group within the specified customer portfolio
- `DELETE https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/{groupID}`: Removes the authorization group based on their unique identifier

The path parameters `{customer}` and `{groupID}` refer to your Sigrid account name and a unique authorization group ID respectively.

For creating groups, the request format is:

```json
{
  "name": "string",
  "description": "string",
  "users": [
    "string($uuid)"
  ]
}
```

Users can provide a number of fields when creating groups.
- The `name` field is simply whatever name the administrator chooses for the group. We recommend a descriptive name either based on which team, division, or responsibility scope this group relates to within your own organization.
- The `description` field is then the description of the group for traceability purposes. We recommend descriptions that describe the group's intended responsibility and/or scope of the portfolio they will manage in Sigrid.
- The `users` field contains the set of users that are members of the authorization group and will inherit the permissions granted to the group. A user is denoted by a UUID representing their unique identifier hash.

A typical response upon group creation has the following format:

```json
{
  "id": "string($uuid)",
  "name": "string",
  "description": "string",
  "users": [
    "string($uuid)"
  ]
}
```

Additional available endpoints include for managing permissions on groups:
- `GET https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups`: Returns a list all authorization groups defined within a portfolio
- `GET https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/{groupID}`: Returns an authorization group based on their unique identifier
- `PUT https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/{groupID}/permissions`: Updates the permissions granted to the authorization group, with all users within the group inheriting the updated permissions. __Deprecated:__ use the [system group endpoints](#managing-system-group-permissions) instead.
- `PUT https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/{groupID}/members`: Updates the set of users that are part of the authorization group

The response format upon successful request of a single authorization group looks like the following:

```json
{
  "id": "string($uuid)",
  "name": "string",
  "description": "string",
  "users": [
      "string($uuid)"
    ]
}
```

The `PUT .../groups/{groupID}/permissions` endpoint is deprecated: access to systems is no longer part of an authorization group, and is granted through [system groups](#managing-system-group-permissions) instead. The deprecated `systems`, `accessToAll`, `updateAt` and `updatedByUser` fields are only present while the legacy permission model is active, and the `systems` and `accessToAll` fields are ignored when creating a group.

The process for updating membership to a group is done in a very similar manner when using the `PUT https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/{groupID}/members` endpoint. Again the request body is required and must contain valid unique IDs for the users to be assigned to the group.

An example request on the same group could be the following:

```shell
$ curl 'https://sigrid-says.com/rest/auth/api/user-management/{customer}/groups/f4a702ac-b998-44e1-a271-840a3f75e6d2/members' -X PUT \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer {SIGRID_PERSONAL_TOKEN}' \
  -d '{
    "users": [ 
      "d987c69d-464f-4276-bea8-5780cc782b97",
      "3fa85f64-5717-4562-b3fc-2c963f66afa6" 
    ]
  }'
```

Successful response format of this request would look like the following, with the updated members now being part of the group:

```json
{
  "id": "f4a702ac-b998-44e1-a271-840a3f75e6d2",
  "name": "string",
  "description": "string",
  "users": [
      "d987c69d-464f-4276-bea8-5780cc782b97",
      "3fa85f64-5717-4562-b3fc-2c963f66afa6" 
    ]
}
```

### Managing system group permissions

In Sigrid, access to systems is managed through system groups. Your systems are organized in a tree, and every node in that tree is a system group, with a `type` of `PORTFOLIO`, `SUBGROUP` or `SYSTEM`. You give access by granting a user or an authorization group a role (`OWNER`, `CONTRIBUTOR` or `VIEWER`) on a system group, and the role also applies to everything below it. If you are new to this, read [what system groups are](../organization-integration/system-groups.md) and [how roles work](../organization-integration/system-groups-access.md) first.

These endpoints replace the deprecated `PUT .../users/{userID}/permissions` and `PUT .../groups/{groupID}/permissions` endpoints. They do not work the same way, so you cannot simply swap one for the other. The deprecated endpoints _replace_ the complete list of systems a user or group has access to. The system group endpoints _grant_ or _revoke_ a role on one system group at a time.

In the system group endpoints below, `...` stands for `https://sigrid-says.com/rest/auth/api`.

#### Changing the access of a single user

There is no separate endpoint for changing the permissions of one specific user. Since the user permissions endpoint is deprecated, you do this through the system group endpoints as well. Every system is a system group of its own, so giving someone access to a system means granting them a role on that system's system group. Taking the access away again works the same way, using `batch-delete`.

1. Find the system group of the system with `GET .../system-groups/{customer}`. Look for the entry with `type` `SYSTEM` and the name of your system in `name`.
2. Grant the role with `POST .../system-groups/{customer}/{systemgroupId}/permissions/users:batch-create`, or revoke it with `users:batch-delete`. There are examples of both below.

If you grant the role on a subgroup instead, the user gets access to every system in that subgroup.

The following endpoints are available:

- `GET https://sigrid-says.com/rest/auth/api/system-groups/{customer}`: Returns all system groups of the portfolio that you can access
- `GET https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}`: Returns a system group based on its unique identifier
- `POST https://sigrid-says.com/rest/auth/api/system-groups/{customer}`: Creates a system group below an existing parent
- `PATCH https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}`: Updates the display name and/or description of a system group
- `PUT https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/parent`: Moves a system group below another parent
- `DELETE https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}`: Deletes a system group
- `POST https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/users:batch-create`: Grants roles to users
- `POST https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/users:batch-delete`: Revokes the access of users
- `POST https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/user-groups:batch-create`: Grants roles to authorization groups
- `POST https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/user-groups:batch-delete`: Revokes the access of authorization groups

The response format upon successful request of a single system group looks like the following:

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "name": "division-a",
  "displayName": "Division A",
  "description": "All systems of division A",
  "type": "SUBGROUP",
  "parentId": "9b2c0e0a-1c1d-4f6e-8a55-0d3f2a9d6b11",
  "users": [
    {
      "id": "d987c69d-464f-4276-bea8-5780cc782b97",
      "role": "OWNER"
    }
  ],
  "userGroups": [
    {
      "id": "f4a702ac-b998-44e1-a271-840a3f75e6d2",
      "role": "VIEWER"
    }
  ]
}
```

- The `type` field is one of `PORTFOLIO`, `SUBGROUP` or `SYSTEM`. The `parentId` field is `null` for the portfolio (root) group.
- The `name` field is the technical name, which is the same name as used elsewhere in the API. The `displayName` is the name that is shown in Sigrid.
- The `users` and `userGroups` fields contain the roles that are granted _directly_ on this system group. This does not include permissions inherited from a parent system group.

#### Response bodies per endpoint

| Endpoint                                             | Status | Response body                                      |
|------------------------------------------------------|--------|----------------------------------------------------|
| `GET .../system-groups/{customer}`                   | `200`  | Object with a `systemGroups` list                  |
| `GET .../system-groups/{customer}/{systemgroupId}`   | `200`  | The system group                                   |
| `POST .../system-groups/{customer}`                  | `201`  | The created system group, plus a `Location` header |
| `PATCH .../system-groups/{customer}/{systemgroupId}` | `200`  | The updated system group                           |

Every "system group" in the table has the format of the single system group shown above. `GET .../system-groups/{customer}` wraps these in an object. The portfolio (root) group has `type` `PORTFOLIO` and a `null` `parentId`, and a system has `type` `SYSTEM`:

```json
{
  "systemGroups": [
    {
      "id": "1c5e8a52-6f0b-4d0e-9a3e-2b7f4c1d9e01",
      "name": "my-portfolio",
      "displayName": "my-portfolio",
      "description": "",
      "type": "PORTFOLIO",
      "parentId": null,
      "users": [],
      "userGroups": []
    },
    {
      "id": "9b2c0e0a-1c1d-4f6e-8a55-0d3f2a9d6b11",
      "name": "division-a",
      "displayName": "Division A",
      "description": "All systems of division A",
      "type": "SUBGROUP",
      "parentId": "1c5e8a52-6f0b-4d0e-9a3e-2b7f4c1d9e01",
      "users": [
        { "id": "d987c69d-464f-4276-bea8-5780cc782b97", "role": "OWNER" }
      ],
      "userGroups": []
    },
    {
      "id": "7e4d2b90-3a15-4c8e-b6f2-5d1a0c9e8f33",
      "name": "system-a",
      "displayName": "system-a",
      "description": "",
      "type": "SYSTEM",
      "parentId": "9b2c0e0a-1c1d-4f6e-8a55-0d3f2a9d6b11",
      "users": [],
      "userGroups": [
        { "id": "f4a702ac-b998-44e1-a271-840a3f75e6d2", "role": "VIEWER" }
      ]
    }
  ]
}
```

`POST` returns `201` with the created system group, which has the same format as shown above, and a `Location` header pointing to the new system group. A newly created subgroup has empty `users` and `userGroups` lists. `PATCH` returns `200` with the updated system group.

The following rules apply, and violating them results in a `400` response:

- Only subgroups can be edited with `PATCH`. The portfolio (root) and the system groups that represent a system cannot be edited, and the `name` is immutable.
- A role that is lower than the role a user or authorization group already inherits from a parent system group is rejected, because it would have no effect.
- Users that already have access to everything (administrators, SIG employees and partner users) cannot be granted a role.
- The list passed to the `batch-create` and `batch-delete` endpoints cannot be empty.

To create a system group, use the following request body. The `description` is optional.

```json
{
  "name": "string",
  "displayName": "string",
  "description": "string",
  "parentId": "9b2c0e0a-1c1d-4f6e-8a55-0d3f2a9d6b11"
}
```

To update a subgroup with `PATCH`, send the `displayName`, the `description` or both. At least one of them is required, and the `displayName` cannot be blank:

```shell
$ curl 'https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}' -X PATCH \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer {SIGRID_PERSONAL_TOKEN}' \
  -d '{ "displayName": "Division A", "description": "All systems of division A" }'
```

To move a system group below another parent, send the `parentId` of the new parent to `PUT .../parent`:

```shell
$ curl 'https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/parent' -X PUT \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer {SIGRID_PERSONAL_TOKEN}' \
  -d '{ "parentId": "9b2c0e0a-1c1d-4f6e-8a55-0d3f2a9d6b11" }'
```

To grant roles, send a non-empty list to `users:batch-create` or `user-groups:batch-create`:

```shell
$ curl 'https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/users:batch-create' -X POST \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer {SIGRID_PERSONAL_TOKEN}' \
  -d '[
    { "id": "d987c69d-464f-4276-bea8-5780cc782b97", "role": "VIEWER" }
  ]'
```

To revoke access, send a non-empty list of IDs to `users:batch-delete` or `user-groups:batch-delete`:

```shell
$ curl 'https://sigrid-says.com/rest/auth/api/system-groups/{customer}/{systemgroupId}/permissions/users:batch-delete' -X POST \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer {SIGRID_PERSONAL_TOKEN}' \
  -d '[ "d987c69d-464f-4276-bea8-5780cc782b97" ]'
```

### Retrieving your capabilities on a system

You can retrieve what the owner of the authentication token is allowed to do on a system. Integrations such as the IDE plugins use this to hide actions that the user is not allowed to perform. For example, users with the `VIEWER` role cannot edit findings.

- `GET https://sigrid-says.com/rest/auth/api/user-capabilities/{customer}/{system}`: Returns the capabilities of the token owner on a system

```json
{ "role": "VIEWER" }
```

The `role` field is one of `OWNER`, `CONTRIBUTOR` or `VIEWER`. Customer administrators have access to everything, so for them the response contains `isAdmin` instead of a role:

```json
{ "isAdmin": true }
```

If you do not have access to the system, the endpoint returns HTTP status 403.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
