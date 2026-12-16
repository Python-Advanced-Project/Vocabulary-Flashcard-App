"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: SearchGUI.create_frame      -> Builds and returns the results frame.
    TODO 2: SearchGUI.show_results      -> Displays one combined details dictionary.
    TODO 3: SearchGUI._format_details   -> Turns the details dictionary into readable text.
    TODO 4: SearchGUI._handle_save      -> Calls the optional save callback.

    This screen only displays search results. It does not call the dictionary
    or Gemini APIs, and it does not write the save file.
"""

import tkinter as tk


class SearchGUI:
    """
    What this class is for
    ----------------------
    This class shows the search result after main.py has fetched the dictionary
    and Gemini data. It does not call the APIs itself.

    The details dictionary it receives is the flat dictionary returned by
    FlashCard.to_dict(). It contains keys like:
        "word", "phonetic", "noun_definition", "noun_synonyms",
        "verb_definition", "explanation", "examples", "questions",
        "tricks", "day", "date", "time"

    Keep it simple:
    - Do not call the dictionary or Gemini APIs here.
    - Do not save anything here directly. Call self.on_save instead.
    - Use only tkinter. No extra imports.

    How it will be used later
    -------------------------
    search = SearchGUI(root, on_save=handle_save)
    base_gui.add_frame(search.create_frame())
    search.show_results(flashcard.to_dict())
    """

    def __init__(self, root, on_save=None, on_flashcard=None) -> None:
        self.root = root
        self.on_save = on_save
        self.on_flashcard = on_flashcard

        self.frame = None
        self.results_text = None
        self.button_frame = None
        self.save_button = None
        self.flashcard_button = None
        self.current_details = None

    def create_frame(self) -> list[tk.Frame]:
        self.frame = tk.Frame(self.root)

        title = tk.Label(self.frame, text="Vocabulary Search", font=("Arial", 24))
        title.pack(pady=8)

        self.results_text = tk.Text(self.frame, height=24, width=72, wrap=tk.WORD)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        self.results_text.config(state=tk.DISABLED)

        self.button_frame = tk.Frame(self.frame)
        self.button_frame.pack(pady=8)

        self.save_button = tk.Button(
            self.button_frame,
            text="Save",
            command=self._handle_save,
        )
        self.save_button.pack(side=tk.LEFT, padx=4)

        self.flashcard_button = tk.Button(
            self.button_frame,
            text="Flashcard",
            command=self._handle_flashcard,
        )
        self.flashcard_button.pack(side=tk.LEFT, padx=4)

        return [self.frame]
        """
        TODO 1: Build the search results frame and return it.

        2. Add a title label with the text "Search Results".
           Pack it at the top with pady=8.
           Pack it with fill=tk.BOTH and expand=True.
        4. Make the text area read-only for now:
               self.results_text.config(state=tk.DISABLED)
        5. Create a Save button:
               self.save_button = tk.Button(
                   self.frame,
                   text="Save",
                   command=self._handle_save,
               )
           Pack it with pady=8.
        6. Do not pack self.frame here. Return it in a list:
               return [self.frame]

        Why a Text widget?
        Search results can be long. A Text widget wraps long lines and lets us
        update the whole result with one insert() call.

        Beginner tip:
        To clear the text area later, use:
            self.results_text.delete("1.0", tk.END)
        To insert text, use:
            self.results_text.insert(tk.END, text)
        """

    def add_frame(self, frames):
        if not isinstance(frames, list):
            frames.pack(padx=12, pady=12)
            return

        for item in frames:
            item.pack(padx=24, pady=24)

    def show_results(self, details):
        """
        TODO 2: Display one combined details dictionary.

        Steps:
        1. Store the dictionary:
               self.current_details = details
        2. If self.results_text is None, return. This means create_frame()
           has not been called yet.
        3. If details is empty or None, show "No results yet." and return.
        4. Turn the dictionary into readable text:
               text = self._format_details(details)
        5. Make the text area editable, clear it, insert the text, then make it
           read-only again:
               self.results_text.config(state=tk.NORMAL)
               self.results_text.delete("1.0", tk.END)
               self.results_text.insert(tk.END, text)
               self.results_text.config(state=tk.DISABLED)

        Do not create new labels for every result. Reusing the Text widget
        keeps the screen simple and avoids a growing list of widgets.
        """
        self.current_details = details
        if self.results_text is None:
            return

        if not details:
            text = "No results yet."
        else:
            text = self._format_details(details)

        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, text)
        self.results_text.config(state=tk.DISABLED)

    def _format_details(self, details):
        """
        TODO 3: Return a readable string built from the details dictionary.

        Keep this simple. Do not try to make a perfect layout.

        Suggested steps:
        1. If details is not a dictionary, return "No results yet."
        2. Start with an empty list of lines:
               lines = []
        3. If "word" is in details, add it as a heading:
               lines.append("Word: " + str(details["word"]))
        4. If "phonetic" is in details and it is not empty, add it.
        5. Loop through every key and value in details.items():
               - skip "word", "phonetic", "day", "date", "time", "questions"
                 because they are shown separately or belong to another screen
               - skip empty values
               - turn underscores into spaces and title-case the key:
                     label = key.replace("_", " ").title()
               - if the value is a list, join it with ", " using a small loop:
                     parts = []
                     for item in value:
                         parts.append(str(item))
                     value = ", ".join(parts)
               - otherwise use str(value)
               - add a line like:
                     lines.append(label + ": " + value)
        6. Return "\n\n".join(lines).

        This will show dictionary keys such as "Noun Definition" and Gemini
        keys such as "Explanation", "Examples", and "Tricks" without needing
        a separate if statement for every key.

        Beginner tip:
        Use a simple for loop and if statements. Do not use list
        comprehensions if they make the code harder to read.
        """
        if not isinstance(details, dict):
            return "No results yet."

        lines = []

        if "word" in details:
            lines.append("Word: " + str(details["word"]))

        if details.get("phonetic"):
            lines.append("Phonetic: " + str(details["phonetic"]))

        for key, value in details.items():
            if key in ["word", "phonetic", "day", "date", "time", "questions"]:
                continue
            if not value:
                continue

            label = key.replace("_", " ").title()

            if isinstance(value, list):
                parts = []
                for item in value:
                    parts.append(str(item))
                value = ", ".join(parts)
            else:
                value = str(value)

            lines.append(label + ": " + value)

        return "\n\n".join(lines)

    def _handle_save(self):
        """
        TODO 4: Call the save callback.

        Steps:
        1. If self.on_save is None, return.
        2. If self.current_details is None, return.
        3. Call self.on_save(self.current_details).

        main.py will decide whether to save this as a word, a flashcard, or
        both. This class only passes the data back.
        """
        if self.on_save is None:
            return
        if self.current_details is None:
            return
        self.on_save(self.current_details)

    def _handle_flashcard(self):
        if self.on_flashcard is None:
            return
        if self.current_details is None:
            return
        self.on_flashcard(self.current_details)


"""
    CONNECTING IT TO THE APP LATER

    When this screen is done, add SearchGUI to gui/__init__.py so main.py can
    use gui.SearchGUI, the same way BaseGUI, CardGUI, and EntryGUI are listed
    there.

    For this task, do not edit main.py or gui/__init__.py yet.
"""
