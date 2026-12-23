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
from tempfile import mkdtemp
from unittest import TestCase
from unittest.mock import patch

from sigridci.sigridci.publish_options import PublishOptions, RunMode
from sigridci.sigridci.reports.azure_pull_request_report import AzurePullRequestReport
from sigridci.sigridci.capability import MAINTAINABILITY
from sigridci.sigridci.reports.combined_markdown_feedback_report import CombinedMarkdownFeedbackReport


class AzurePullRequestReportTest(TestCase):

    def testCommentIsDependentOnStatus(self):
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, capabilities=[MAINTAINABILITY])
        good = {MAINTAINABILITY : {"newCodeRatings" : {"MAINTAINABILITY" : 5.0}}}
        bad = {MAINTAINABILITY : {"newCodeRatings" : {"MAINTAINABILITY" : 2.0}}}
        report = AzurePullRequestReport(CombinedMarkdownFeedbackReport({}))

        self.assertEqual("closed", report.buildRequestBody("", good, options)["status"])
        self.assertEqual("closed", report.buildRequestBody("", bad, options)["status"])

    def testPostNewComment(self):
        tempDir = mkdtemp()

        mockAzureResponse = {
            "value": [
                {
                    "id": 1,
                    "comments": [
                        {
                            "id": 2,
                            "content": "This is a comment"
                        }
                    ]
                }
            ]
        }

        azure = MockAzure(mockAzureResponse)
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, tempDir, capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        self.assertEqual(["GET", "POST"], azure.calledEndPoints)

    @patch.dict(os.environ, {
        "SYSTEM_TEAMFOUNDATIONCOLLECTIONURI": "https://dev.azure.com/exampleorg/",
        "SYSTEM_TEAMPROJECTID": "ExampleProject",
        "BUILD_REPOSITORY_NAME": "My Repo",
        "SYSTEM_PULLREQUEST_PULLREQUESTID": "123",
    }, clear=True)
    def testBuildURLEncodesRepositoryNameWithSpaces(self):
        report = AzurePullRequestReport(CombinedMarkdownFeedbackReport({}))
        url = report.buildURL(None)

        self.assertNotIn(" ", url)
        self.assertIn("My%20Repo", url)

    @patch.dict(os.environ, {
        "SYSTEM_TEAMFOUNDATIONCOLLECTIONURI": "https://dev.azure.com/exampleorg/",
        "SYSTEM_TEAMPROJECTID": "ExampleProject",
        "BUILD_REPOSITORY_NAME": "My Repo",
        "BUILD_REPOSITORY_ID": "00000000-0000-0000-0000-000000000000",
        "SYSTEM_PULLREQUEST_PULLREQUESTID": "123",
    }, clear=True)
    def testBuildURLPrefersRepositoryId(self):
        report = AzurePullRequestReport(CombinedMarkdownFeedbackReport({}))
        url = report.buildURL(None)

        self.assertIn("00000000-0000-0000-0000-000000000000", url)
        self.assertNotIn("My", url)

    def testUpdateExistingComment(self):
        tempDir = mkdtemp()

        mockAzureResponse = {
            "value": [
                {
                    "id": 1,
                    "comments": [
                        {
                            "id": 2,
                            "content": "# Sigrid Maintainability feedback\n\n*Sigrid CI feedback for Maintainability.*"
                        }
                    ]
                }
            ]
        }

        azure = MockAzure(mockAzureResponse)
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, tempDir, capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        self.assertEqual(["GET", "PATCH", "PATCH"], azure.calledEndPoints)
        self.assertEqual("https://example.com/threads/1/comments/2", azure.calledURLs[1])
        self.assertEqual(["content"], list(azure.calledBodies[1].keys()))
        self.assertIn("Sigrid CI feedback for Maintainability.", azure.calledBodies[1]["content"])
        self.assertEqual("https://example.com/threads/1", azure.calledURLs[2])
        self.assertEqual({"status": "closed"}, azure.calledBodies[2])

    def testUpdateDoesNotAddCommentsToExistingThread(self):
        mockAzureResponse = {
            "value": [
                {
                    "id": 1,
                    "comments": [
                        {
                            "id": 2,
                            "content": "# Sigrid Maintainability feedback\n\n*Sigrid CI feedback for Maintainability.*"
                        }
                    ]
                }
            ]
        }

        azure = MockAzure(mockAzureResponse)
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, mkdtemp(), capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        for method, body in zip(azure.calledEndPoints, azure.calledBodies):
            if method == "PATCH":
                self.assertNotIn("comments", body)

    def testIgnoreDeletedComments(self):
        mockAzureResponse = {
            "value": [
                {
                    "id": 1,
                    "comments": [
                        {
                            "id": 2,
                            "isDeleted": True,
                            "content": "# Sigrid Maintainability feedback\n\n*Sigrid CI feedback for Maintainability.*"
                        }
                    ]
                }
            ]
        }

        azure = MockAzure(mockAzureResponse)
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, mkdtemp(), capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        self.assertEqual(["GET", "POST"], azure.calledEndPoints)

    def testGetRequestHasNoBody(self):
        azure = MockAzure({"value": []})
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, mkdtemp(), capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        self.assertEqual(["GET", "POST"], azure.calledEndPoints)
        self.assertIsNone(azure.calledBodies[0])

    @patch.dict(os.environ, {
        "SYSTEM_TEAMFOUNDATIONCOLLECTIONURI": "https://dev.azure.com/exampleorg/",
        "SYSTEM_TEAMPROJECTID": "ExampleProject",
        "BUILD_REPOSITORY_ID": "repo",
        "SYSTEM_PULLREQUEST_PULLREQUESTID": "123",
    }, clear=True)
    def testBuildCommentURL(self):
        report = AzurePullRequestReport(CombinedMarkdownFeedbackReport({}))
        url = report.buildCommentURL(1, 2)

        self.assertEqual("https://dev.azure.com/exampleorg/ExampleProject/_apis/git/repositories/repo/" +
            "pullRequests/123/threads/1/comments/2?api-version=6.0", url)

    def testPostNewCommentIfExistingCommentIsForDifferentCapabilities(self):
        tempDir = mkdtemp()

        mockAzureResponse = {
            "value": [
                {
                    "id": 1,
                    "comments": [
                        {
                            "id": 2,
                            "content": "# Sigrid Security feedback\n\n*Sigrid CI feedback for Security.*"
                        }
                    ]
                }
            ]
        }

        azure = MockAzure(mockAzureResponse)
        options = PublishOptions("aap", "noot", RunMode.FEEDBACK_ONLY, tempDir, capabilities=[MAINTAINABILITY])
        feedback = {MAINTAINABILITY : {"newCodeRatings": {}, "baselineRatings": {}, "changedCodeBeforeRatings" : {}}}
        azure.generate("1234", feedback, options)

        self.assertEqual(["GET", "POST"], azure.calledEndPoints)


class MockAzure(AzurePullRequestReport):
    def __init__(self, response):
        super().__init__(CombinedMarkdownFeedbackReport({}))
        self.response = response
        self.calledEndPoints = []
        self.calledURLs = []
        self.calledBodies = []

    def isSupported(self, options):
        return True

    def buildURL(self, threadId):
        return f"https://example.com/threads/{threadId}" if threadId else "https://example.com/threads"

    def buildCommentURL(self, threadId, commentId):
        return f"https://example.com/threads/{threadId}/comments/{commentId}"

    def callAzure(self, method, body, url):
        self.calledEndPoints.append(method)
        self.calledURLs.append(url)
        self.calledBodies.append(body)
        return self

    def read(self):
        return json.dumps(self.response)
