import requests
from requests.exceptions import RequestException, Timeout

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.config.settings import API_KEY, API_MODEL, API_URL, LANGUAGE_TOOL_URL


class LanguageToolClient:
    BASE_URL = LANGUAGE_TOOL_URL
    TIMEOUT = 10  # seconds

    def check_grammar(self, text: str, language: str = "auto") -> dict:
        try:
            response = requests.post(
                self.BASE_URL,
                data={"text": text, "language": language},
                timeout=self.TIMEOUT,
            )
            response.raise_for_status()
            return response.json()
        except Timeout as e:
            raise ServiceCustomException("LanguageTool request timed out") from e
        except RequestException as e:
            raise ServiceCustomException("LanguageTool request failed") from e


class GroqClient:
    def __init__(self, api_key: str = API_KEY, model: str = API_MODEL):
        self.api_key = api_key
        self.model = model

    def summarize_text(self, text: str):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are an expert summarizer."},
                {"role": "user", "content": f"Summarize the following text:\n{text}"},
            ],
        }
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()


class DropBoxClient:
    pass


class MarkdownRenderClient:
    pass
