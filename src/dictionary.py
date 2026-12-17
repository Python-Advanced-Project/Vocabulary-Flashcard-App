import requests


class DictionaryAPI:
    """Small wrapper around a Free Dictionary API URL."""

    def __init__(self, url) -> None:
        # The URL is built by CreateUrl in main.py and passed in here.
        self.url = url

    def get_response(self):
        """Request the URL and return the decoded JSON response."""
        try:
            response = requests.get(self.url)
            # raise_for_status() turns HTTP errors (such as a 404 for a word
            # that does not exist) into exceptions, so we handle them below.
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            # Network problems and HTTP errors are wrapped in RuntimeError so
            # the caller can show one clear error message to the user.
            raise RuntimeError("Dictionary API request failed: " + str(error))
        except ValueError as error:
            # response.json() raises ValueError if the body is not valid JSON.
            raise RuntimeError(
                "Dictionary API returned an invalid response: " + str(error)
            )
