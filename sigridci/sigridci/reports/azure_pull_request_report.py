# Copyright Software Improvement Group
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import json
import os
import ssl
import urllib.parse
import urllib.request
from typing import Any, Union

from .combined_markdown_feedback_report import CombinedMarkdownFeedbackReport
from .report import Report
from ..api_caller import ApiCaller
from ..publish_options import RunMode, PublishOptions
from ..upload_log import UploadLog


class AzurePullRequestReport(Report):
    AZURE_API_VERSION = "6.0"

    def __init__(self, masterReport: CombinedMarkdownFeedbackReport):
        self.masterReport = masterReport

        certPath = os.getenv("SIGRID_AZURE_CA_CERT_PATH")
        self.sslContext = ssl.create_default_context(cafile=certPath) if certPath else None

    def generate(self, analysisId: str, feedback: dict, options: PublishOptions) -> None:
        if not self.isSupported(options):
            return

        UploadLog.log("Sending feedback to Azure DevOps API")

        markdown = self.masterReport.renderMarkdown(analysisId, feedback, options)

        try:
            # We want to update the existing comment, to avoid spamming people with new
            # comments every time they make a commit. We have no way to persist this,
            # so we need to check the existing comments.
            existing = self.findExistingSigridComment(options)

            if existing is None:
                self.callAzure("POST", self.buildRequestBody(markdown, feedback, options), self.buildURL(None))
                UploadLog.log("Published new feedback to Azure DevOps")
            else:
                # Updating the thread will not change the comment text.
                # So we need to update the comment and thread status separately.
                threadId, commentId = existing
                self.callAzure("PATCH", {"content": markdown}, self.buildCommentURL(threadId, commentId))
                self.callAzure("PATCH", {"status": self.getCommentStatus(feedback, options)}, self.buildURL(threadId))
                UploadLog.log("Updated existing feedback in Azure DevOps")
        except SystemExit as e:
            print(f"Failed to publish feedback to Azure DevOps: {e}")

    def isSupported(self, options):
        return "SYSTEM_ACCESSTOKEN" in os.environ and \
            "SYSTEM_PULLREQUEST_PULLREQUESTID" in os.environ and \
            options.runMode == RunMode.FEEDBACK_ONLY

    def findExistingSigridComment(self, options: PublishOptions) -> Union[tuple[str, str], None]:
        existingThreads = json.load(self.callAzure("GET", None, self.buildURL(None)))

        for thread in existingThreads["value"]:
            for comment in thread.get("comments", []):
                if not comment.get("isDeleted") and self.masterReport.isExistingFeedback(options, comment.get("content")):
                    return thread["id"], comment["id"]

        return None

    def callAzure(self, method: str, body: Union[dict[str, Any], None], url: str) -> Any:
        data = json.dumps(body).encode("utf-8") if body is not None else None
        request = urllib.request.Request(url, data, method=method)
        request.add_header("Authorization", f"Bearer {os.environ['SYSTEM_ACCESSTOKEN']}")
        request.add_header("Content-Type", "application/json")

        api = ApiCaller("Azure DevOps", pollInterval=5)
        return api.retryRequest(lambda: urllib.request.urlopen(request, context=self.sslContext))

    def buildURL(self, threadId: Union[str, None]) -> str:
        baseURL = os.environ["SYSTEM_TEAMFOUNDATIONCOLLECTIONURI"]
        project = urllib.parse.quote(os.environ["SYSTEM_TEAMPROJECTID"], safe="")
        repo = urllib.parse.quote(os.environ.get("BUILD_REPOSITORY_ID") or os.environ["BUILD_REPOSITORY_NAME"], safe="")
        pr = urllib.parse.quote(os.environ["SYSTEM_PULLREQUEST_PULLREQUESTID"], safe="")

        if threadId:
            return f"{baseURL}{project}/_apis/git/repositories/{repo}/pullRequests/{pr}/threads/{threadId}?api-version={self.AZURE_API_VERSION}"
        else:
            return f"{baseURL}{project}/_apis/git/repositories/{repo}/pullRequests/{pr}/threads?api-version={self.AZURE_API_VERSION}"

    def buildCommentURL(self, threadId: str, commentId: str) -> str:
        baseURL = self.buildURL(threadId).split("?")[0]
        return f"{baseURL}/comments/{commentId}?api-version={self.AZURE_API_VERSION}"

    def buildRequestBody(self, markdown, feedback, options):
        return {
            "comments": [{
                "parentCommentId": 0,
                "content": markdown,
                "commentType": "text"
            }],
            "status": self.getCommentStatus(feedback, options)
        }

    def getCommentStatus(self, feedback, options):
        if self.masterReport.getExitCode(feedback, options) == 0:
            return "closed"
        else:
            return "active"
