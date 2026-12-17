"""Application entry point and shared handlers.

The GUI calls the handler functions below when the user searches, saves a
word, or finishes a quiz. Keeping these handlers here lets the GUI classes
stay focused on drawing widgets instead of calling APIs or writing files.
"""

import json
import random

import gui
import src
import utils

# File names are relative to the folder the app is run from (see FilePath).
KEY_FILE = "key.env"
SAVE_FILE = "save.json"

# Base URL for the Free Dictionary API; the searched word is appended as a path.
BASE_DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en"

# Headers tell ParseJSON which keys to keep. Because these are dictionaries,
# the values double as fallbacks when an API response is missing a key.
# That gives the GUI predictable keys (for example, "examples" is always a
# list), so it does not have to guard against every missing field.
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
    """Return the save file path used by every reader and writer."""
    # Centralising the path here keeps reads and writes pointed at one file.
    return utils.FilePath(SAVE_FILE).get_path()


def load_save_data():
    """Load the save file and always return a valid save dictionary.

    A missing file (first run) or broken JSON falls back to an empty save.
    Type checks protect the rest of the app from hand-edited or malformed
    save files.
    """
    try:
        with open(save_file_path(), "r", encoding="utf-8") as file:
            save_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        # First run or corrupt file: start with a clean, empty structure.
        return {"words": [], "scores": []}

    # The save file must be a dictionary with two lists inside it.
    if not isinstance(save_data, dict):
        return {"words": [], "scores": []}

    if not isinstance(save_data.get("words"), list):
        save_data["words"] = []
    if not isinstance(save_data.get("scores"), list):
        save_data["scores"] = []

    return save_data


def get_saved_word(word):
    """Return saved details for a word, or None if it is not saved yet."""
    # Normalise the search so "Run", " run " and "run" all match the same word.
    target = str(word).strip().lower()
    if not target:
        return None

    for entry in load_save_data().get("words", []):
        # Skip malformed entries instead of crashing the whole search.
        if not isinstance(entry, dict):
            continue
        details = entry.get("details", {})
        if not isinstance(details, dict):
            continue
        saved_word = str(details.get("word", "")).strip().lower()
        if saved_word == target:
            return details

    return None


def get_saved_questions():
    """Collect every quiz question stored in saved words."""
    questions = []

    for entry in load_save_data().get("words", []):
        # Be defensive: a bad entry should not hide the other saved words.
        if not isinstance(entry, dict):
            continue

        details = entry.get("details", {})
        if not isinstance(details, dict):
            continue

        saved_questions = details.get("questions", [])
        if isinstance(saved_questions, list):
            questions.extend(saved_questions)

    return questions


def handle_app_start():
    """Create or normalise the save file when the app starts."""
    # Writing the loaded/normalised data back guarantees the file exists and
    # has the expected {"words": [], "scores": []} shape before the app saves.
    save_data = load_save_data()
    with open(save_file_path(), "w", encoding="utf-8") as file:
        json.dump(save_data, file, indent=4)


def handle_word_save(details):
    """Save the currently displayed word details (SearchGUI Save callback)."""
    dateandtime = utils.DateAndTime().get_datetime()
    # ParseToSaveFormat adds the date wrapper around the word details.
    save_details = utils.ParseToSaveFormat(details, dateandtime).get_save()

    # SaveDetails handles duplicate checks and writing to save.json.
    saver = utils.SaveDetails(save_file_path(), save_details)
    saver.save_word()


def handle_score_save(score, total):
    """Save a completed quiz score (QuizGUI on_finish callback)."""
    dateandtime = utils.DateAndTime().get_datetime()
    # The score's details include the time so the saved history shows when the
    # quiz was taken; the wrapper date is added by ParseToSaveFormat.
    source = {"score": score, "total": total, "time": dateandtime["time"]}
    save_details = utils.ParseToSaveFormat(source, dateandtime).get_save()

    utils.SaveDetails(save_file_path(), save_details).save_score()


def handle_search(word):
    """Return combined details for a word from the cache or both APIs."""
    # Reusing saved details avoids unnecessary API calls and keeps the result
    # consistent with what is stored in save.json.
    saved_details = get_saved_word(word)
    if saved_details is not None:
        return saved_details

    api_url = utils.CreateUrl(BASE_DICTIONARY_API_URL, word).get_url()

    dictionary_response = src.DictionaryAPI(api_url).get_response()

    parsed_dictionary_response = utils.ParseJSON(
        dictionary_response, DICTIONARY_HEADERS
    ).parse()

    parsed_gemini_response = handle_gemini(word)

    # Merge Gemini first and dictionary second so dictionary fields win if both
    # outputs happen to share a key. "word" and "phonetic" come from the
    # dictionary response.
    details = {}
    details.update(parsed_gemini_response)
    details.update(parsed_dictionary_response)
    return details


def handle_gemini(word):
    """Read the API key and return parsed Gemini details for a word."""
    path = utils.FilePath(KEY_FILE).get_path()
    api_key = utils.ReadApiKey(path).get_key()
    gemini_response = src.GeminiAPI(word, api_key).get_response()

    # Gemini returns a JSON string, which ParseJSON converts to a dictionary.
    parsed_gemini_response = utils.ParseJSON(gemini_response, GEMINI_HEADERS).parse()

    return parsed_gemini_response


def main():
    """Build the main window, wire up callbacks, and start the event loop."""
    # Make sure save.json exists before any screen tries to read it.
    handle_app_start()

    # One root window is shared by every screen.
    base_gui = gui.BaseGUI()
    root = base_gui.create_window()

    # The GUI classes receive callbacks so they do not need to import main.py
    # or call APIs/save files directly.
    search_gui = gui.SearchGUI(
        root,
        on_save=handle_word_save,
        on_flashcard=lambda details: gui.CardGUI(root, details).open_flashcard(),
    )
    search_gui.create_frame()

    saved_gui = gui.SavedGUI(root, save_file=save_file_path())
    saved_gui.create_frame()

    quiz_gui = gui.QuizGUI(root, on_finish=handle_score_save)
    quiz_gui.create_frame()

    # Keep screen frames in one dictionary so switching screens is simple.
    screens = {
        "search": search_gui.frame,
        "saved": saved_gui.frame,
        "quiz": quiz_gui.frame,
    }

    def show_screen(name):
        target = screens.get(name)
        if target is None:
            return

        # Hide every screen first; only the chosen screen should be visible.
        for frame in screens.values():
            frame.pack_forget()

        # Reload saved items whenever the Saved screen is opened so newly
        # saved words/scores appear immediately.
        if name == "saved":
            saved_gui.refresh()

        target.pack(fill="both", expand=True, padx=12, pady=12)

    def start_quiz():
        questions = get_saved_questions()
        # Quiz is capped at 10 questions; min() also handles fewer than 10.
        count = min(10, len(questions))
        # random.sample picks unique questions instead of repeating the same
        # question within one quiz.
        selected = random.sample(questions, count)

        quiz_gui.start_quiz(selected)
        show_screen("quiz")

    menu_gui = gui.MenuGUI(
        root,
        on_search=lambda: show_screen("search"),
        on_quiz=start_quiz,
        on_saved=lambda: show_screen("saved"),
    )
    # create_menu() returns a list so other GUIs follow the same pattern.
    for menu_frame in menu_gui.create_menu():
        menu_frame.pack(fill="x")

    def on_search(word):
        word = word.strip()

        # Empty input cannot be looked up; show a message instead of calling
        # the API with an empty word.
        if not word:
            search_gui.show_error("Please enter a word")
            return

        # Show "Searching..." before the blocking API requests start.
        search_gui.show_loading()
        try:
            details = handle_search(word)
        # handle_search does not catch these errors, so they arrive here.
        # Only the first matching except block runs; keep specific errors
        # before the final Exception fallback.
        except ValueError as error:
            # ParseJSON raises ValueError for invalid JSON; UnicodeDecodeError
            # (for example, a key.env that is not UTF-8) is also a ValueError.
            search_gui.show_error("Invalid data: " + str(error))
        except RuntimeError as error:
            # DictionaryAPI and GeminiAPI wrap request/API failures here.
            search_gui.show_error("API error: " + str(error))
        except OSError as error:
            # Missing/unreadable key.env or save.json raises OSError subclasses
            # such as FileNotFoundError and PermissionError.
            search_gui.show_error("File error: " + str(error))
        except Exception as error:
            # Fallback so unexpected errors still appear in the GUI instead of
            # escaping the Tkinter callback.
            search_gui.show_error("Unexpected error: " + str(error))
        else:
            search_gui.show_results(details)

    # The search entry lives inside the search screen. create_entry() returns
    # [entry, button, frame], so index 2 is the container frame.
    search_entry = gui.EntryGUI(search_gui.frame, on_search)
    entry_frame = search_entry.create_entry("Search")[2]
    search_gui.add_frame(entry_frame)
    # Place the entry above the results text widget.
    entry_frame.pack_configure(before=search_gui.results_text)

    show_screen("search")
    root.mainloop()


if __name__ == "__main__":
    main()
