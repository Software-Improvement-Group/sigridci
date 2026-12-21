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

from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit


def maskUrl(url: str) -> str:
    """Hides the query string, which can contain credentials such as presigned URL signatures and security tokens. Also any fragment (#...) at the end of the url is omitted."""
    parts = urlsplit(url)
    if not parts.query:
        return url
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "<masked>", ""))


class UploadLog:
    history: list[str] = []

    @staticmethod
    def log(message: str) -> None:
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S%Z")
        print(f"{timestamp}  {message}", flush=True)
        UploadLog.history.append(message)

    @staticmethod
    def clear() -> None:
        UploadLog.history.clear()
