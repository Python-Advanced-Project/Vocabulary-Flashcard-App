"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

import json

# from google import genai

SEARCH_WORD = "fire"
KEY_FILE = "key.env"

JSON_SCHEMA = {
    "explanation": "Simple explanation of the provided word",
    "examples": {
        "sentence_1": "Example sentence of the provided word",
        "sentence_2": "Example sentence of the provided word",
    },
    "questions": {
        "question_1": "Quiz question based in vocabulary building on the provided word",
        "question_2": "Quiz question based in vocabulary building on the provided word",
        "question_3": "Quiz question based in vocabulary building on the provided word",
    },
    "tricks": "Memory tricks based in vocabulary building for the provided word",
}

PROMPT = f"The provided word is {SEARCH_WORD}. Follow JSON schema.<JSONSchema>{json.dumps(JSON_SCHEMA)}</JSONSchema>"


def main():
    pass


if __name__ == "__main__":
    main()
