"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

from google import genai

import utils

KEY_FILE = "key.env"
SEARCH_WORD = "Awesome"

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
    file_path = utils.FilePath(KEY_FILE).get_path()
    API_KEY = utils.ReadApiKey(file_path).get_key()
    client = genai.Client(api_key=API_KEY)

    interaction = client.interactions.create(
        model="gemini-3.1-flash-lite",
        input=PROMPT,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": utils.GeminiOutput.model_json_schema(),
        },
    )

    response = utils.ParseJSON(interaction.output_text).parse()

    dictionary_url = utils.CreateUrl(
        BASE_DICTIONARY_API_URL, SEARCH_WORD.lower()
    ).get_url()

    print(response)
    print(dictionary_url)
    print(utils.DateAndTime().get_datetime())


if __name__ == "__main__":
    main()
