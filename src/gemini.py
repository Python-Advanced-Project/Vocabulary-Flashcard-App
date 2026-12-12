"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

from google import genai


class GeminiAPI:
    def __init__(self, url) -> None:
        self.url = url

        """
        TODO: Add a function that calls the Gemini API
        using the provided url and returns a response
        """
