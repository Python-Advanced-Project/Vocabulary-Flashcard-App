"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

import json

SEARCH_WORD = ""
KEY_FILE = "key.env"

JSON_SCHEMA = {
    "explanation": "Simple explanation of the provided word",
    "example": "Example sentences of the provided word",
    "questions": {
        "question_1": "Quiz question on the provided word",
        "question_2": "Quiz question on the provided word",
        "question_3": "Quiz question on the provided word",
    },
    "tricks": "Memory tricks for the provided word",
}

PROMPT = f"The provided word is {SEARCH_WORD}. Follow JSON schema.<JSONSchema>{json.dumps(JSON_SCHEMA)}</JSONSchema>"


def main():
    pass
