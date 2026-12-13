"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

# import json

# from google import genai

# import requests
# from utils import GeminiOutput

KEY_FILE = "key.env"
SEARCH_WORD = ""

# DICTIONARY STUFF
BASE_DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en"

# GEMINI STUFF
PROMPT = f"""The provided word is {SEARCH_WORD}.
    SENTENCES: Return a maximum of two example sentences.
    QUIZ QUESTIONS: Return a maximum of three quiz questions. Ensure you randomize the correct option's index for each question.
    OPTIONS: Use simpler vocabulary or equivalent vocabulary words (if no simpler words) to the provided word in the options.
    IMPORTANT: Return only the raw JSON, no backticks, no markdown formatting, no additional text.
    """


def main():
    pass


if __name__ == "__main__":
    main()
