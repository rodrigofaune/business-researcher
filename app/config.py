# Copyright 2025 Google LLC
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

import os
import warnings
from dataclasses import dataclass

import google.auth

# Suppress common ADK experimental warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic._internal._fields")
warnings.filterwarnings("ignore", category=UserWarning, module="google.adk.cli.fast_api")
warnings.filterwarnings("ignore", category=UserWarning, module="google.adk.auth.credential_service.in_memory_credential_service")
warnings.filterwarnings("ignore", message=".*Field name.*shadows an attribute.*")
warnings.filterwarnings("ignore", message=".*EXPERIMENTAL.*")

# To use AI Studio credentials:
# 1. Create a .env file in the /app directory with:
#    GOOGLE_GENAI_USE_VERTEXAI=FALSE
#    GOOGLE_API_KEY=PASTE_YOUR_ACTUAL_API_KEY_HERE
# 2. This will override the default Vertex AI configuration
_, project_id = google.auth.default()
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id)
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "global")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")


@dataclass
class ResearchConfiguration:
    """Configuration for research-related models and parameters.

    Attributes:
        critic_model (str): Model for evaluation tasks.
        worker_model (str): Model for working/generation tasks.
        max_search_iterations (int): Maximum search iterations allowed.
        webscraping_enabled (bool): Enable webscraping capabilities.
        scraping_delay (float): Minimum delay between scraping requests in seconds.
        max_content_length (int): Maximum content length for scraped content.
        api_call_delay (float): Delay between API calls to avoid rate limiting.
        use_lightweight_models (bool): Use lighter models to reduce API load.
    """

    critic_model: str = "gemini-2.5-flash"  # Changed from pro to reduce load
    worker_model: str = "gemini-2.5-flash"
    max_search_iterations: int = 3  # Reduced from 5 to avoid overload
    webscraping_enabled: bool = True
    scraping_delay: float = 2.0
    max_content_length: int = 8000
    api_call_delay: float = 1.0  # 1 second delay between API calls
    use_lightweight_models: bool = True


config = ResearchConfiguration()
