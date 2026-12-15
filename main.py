"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

# import json

# from google import genai

# import requests
# from utils import GeminiOutput
import gui
import src
import utils

KEY_FILE = "key.env"
SEARCH_WORD = ""

# DICTIONARY STUFF
BASE_DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en"

# HEADERS FOR PARSING
DICTIONARY_HEADERS = {
    "word": "",
    "phonetic": "",
}
GEMINI_HEADERS = {
    "explanation": "",
    "examples": [],
    "questions": [],
    "tricks": "",
}


def handle_search(word):
    api_url = utils.CreateUrl(BASE_DICTIONARY_API_URL, word).get_url()

    dictionary_response = src.DictionaryAPI(api_url).get_response()

    parsed_dictionary_response = utils.ParseJSON(
        dictionary_response, DICTIONARY_HEADERS
    ).parse()
    print(parsed_dictionary_response)

    handle_gemini(word)


def handle_gemini(word):
    path = utils.FilePath(KEY_FILE).get_path()
    api_key = utils.ReadApiKey(path).get_key()
    gemini_response = src.GeminiAPI(word, api_key).get_response()

    parsed_gemini_response = utils.ParseJSON(gemini_response, GEMINI_HEADERS).parse()

    print(parsed_gemini_response)


def main():
    base_gui = gui.BaseGUI()
    root = base_gui.create_window()

    entry_1 = gui.EntryGUI(root, handle_search)
    entry_1.create_entry("Search")

    flashcard = gui.CardGUI(root).create_flashcard()
    base_gui.add_frame(flashcard)

    root.mainloop()


if __name__ == "__main__":
    main()
