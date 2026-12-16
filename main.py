"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class GeminiAPI         -> Creates and returns a URL using the API url and word provided
"""

import json

import gui
import src
import utils

KEY_FILE = "key.env"
SAVE_FILE = "save.json"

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


def save_file_path():
    return utils.FilePath(SAVE_FILE).get_path()


def load_save_data():
    try:
        with open(save_file_path(), "r", encoding="utf-8") as file:
            save_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"words": [], "scores": []}

    if not isinstance(save_data, dict):
        return {"words": [], "scores": []}

    save_data.pop("flashcards", None)
    if not isinstance(save_data.get("words"), list):
        save_data["words"] = []
    if not isinstance(save_data.get("scores"), list):
        save_data["scores"] = []

    return save_data


def get_saved_word(word):
    target = str(word).strip().lower()
    if not target:
        return None

    for entry in load_save_data().get("words", []):
        if not isinstance(entry, dict):
            continue
        details = entry.get("details", {})
        if not isinstance(details, dict):
            continue
        saved_word = str(details.get("word", "")).strip().lower()
        if saved_word == target:
            return details

    return None


def handle_app_start():
    # Create the save file on first run and remove the old flashcards section
    # from any file saved by an earlier version.
    save_data = load_save_data()
    with open(save_file_path(), "w", encoding="utf-8") as file:
        json.dump(save_data, file, indent=4)


def handle_word_save(details):
    dateandtime = utils.DateAndTime().get_datetime()
    save_details = utils.ParseToSaveFormat(details, dateandtime).get_save()

    saver = utils.SaveDetails(save_file_path(), save_details)
    saver.save_word()


def handle_score_save(score, total):
    dateandtime = utils.DateAndTime().get_datetime()
    source = {"score": score, "total": total}
    save_details = utils.ParseToSaveFormat(source, dateandtime).get_save()

    utils.SaveDetails(save_file_path(), save_details).save_score()


def handle_search(word):
    saved_details = get_saved_word(word)
    if saved_details is not None:
        return saved_details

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
    handle_app_start()

    base_gui = gui.BaseGUI()
    root = base_gui.create_window()

    search_gui = gui.SearchGUI(
        root,
        on_save=handle_word_save,
        on_flashcard=lambda details: gui.CardGUI(root, details).open_flashcard(),
    )
    search_gui.create_frame()

    saved_gui = gui.SavedGUI(root, save_file=save_file_path())
    saved_gui.create_frame()

    screens = {
        "search": search_gui.frame,
        "saved": saved_gui.frame,
    }

    def show_screen(name):
        target = screens.get(name)
        if target is None:
            return

        for frame in screens.values():
            frame.pack_forget()

        if name == "saved":
            saved_gui.refresh()

        target.pack(fill="both", expand=True, padx=12, pady=12)

    menu_gui = gui.MenuGUI(
        root,
        on_search=lambda: show_screen("search"),
        on_quiz=lambda: show_screen("quiz"),
        on_saved=lambda: show_screen("saved"),
    )
    for menu_frame in menu_gui.create_menu():
        menu_frame.pack(fill="x")

    def on_search(word):
        details = handle_search(word)
        search_gui.show_results(details)

    search_entry = gui.EntryGUI(search_gui.frame, on_search)
    entry_frame = search_entry.create_entry("Search")[2]
    search_gui.add_frame(entry_frame)
    entry_frame.pack_configure(before=search_gui.results_text)

    show_screen("search")
    root.mainloop()


if __name__ == "__main__":
    main()
