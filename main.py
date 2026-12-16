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

    parsed_gemini_response = handle_gemini(word)

    details = {}
    details.update(parsed_gemini_response)
    details.update(parsed_dictionary_response)
    return details


def handle_gemini(word):
    path = utils.FilePath(KEY_FILE).get_path()
    api_key = utils.ReadApiKey(path).get_key()
    gemini_response = src.GeminiAPI(word, api_key).get_response()

    parsed_gemini_response = utils.ParseJSON(gemini_response, GEMINI_HEADERS).parse()

    return parsed_gemini_response


def main():
    base_gui = gui.BaseGUI()
    root = base_gui.create_window()

    menu_gui = gui.MenuGUI(root)
    base_gui.add_frame(menu_gui.create_menu())

    search_gui = gui.SearchGUI(root)
    base_gui.add_frame(search_gui.create_frame())

    def on_search(word):
        details = handle_search(word)
        search_gui.show_results(details)

    search_entry = gui.EntryGUI(search_gui.frame, on_search)
    entry_frame = search_entry.create_entry("Search")[2]
    search_gui.add_frame(entry_frame)
    entry_frame.pack_configure(before=search_gui.results_text)

    root.mainloop()


if __name__ == "__main__":
    main()
