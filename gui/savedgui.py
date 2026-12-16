"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: SavedGUI.create_frame      -> Builds and returns the saved items frame.
    TODO 2: SavedGUI.refresh           -> Loads the save file and displays it.
    TODO 3: SavedGUI._load_save_data   -> Reads the JSON save file safely.
    TODO 4: SavedGUI._format_save_data -> Turns the save dictionary into readable text.

    This screen only reads the save file. SaveDetails is still the only class
    that writes to it.
"""

import json
import tkinter as tk


class SavedGUI:
    """
    What this class is for
    ----------------------
    This class shows everything that has been saved in the JSON save file.
    It does not save anything. SaveDetails handles writing.

    The save file has three lists:
        "words", "flashcards", "scores"

    Keep it simple:
    - Only use json and tkinter.
    - Do not use SaveDetails here. It is for writing, not reading.
    - Show all saved items. Do not filter or reorder them yet.

    How it will be used later
    -------------------------
    saved = SavedGUI(root, save_file="save_data.json")
    base_gui.add_frame(saved.create_frame())
    saved.refresh()
    """

    def __init__(self, root, save_file) -> None:
        self.root = root
        self.save_file = save_file

        self.frame = None
        self.saved_text = None
        self.refresh_button = None
        self.current_save_data = None

    def create_frame(self) -> list[tk.Frame]:
        """
        TODO 1: Build the saved items frame and return it.

        Steps:
        1. Create the outer frame:
               self.frame = tk.Frame(self.root)
        2. Add a title label with the text "Saved Items".
           Pack it at the top with pady=8.
        3. Create a text area for the saved data:
               self.saved_text = tk.Text(
                   self.frame,
                   height=20,
                   width=70,
                   wrap=tk.WORD,
               )
           Pack it with fill=tk.BOTH and expand=True.
        4. Make the text area read-only for now:
               self.saved_text.config(state=tk.DISABLED)
        5. Create a Refresh button:
               self.refresh_button = tk.Button(
                   self.frame,
                   text="Refresh",
                   command=self.refresh,
               )
           Pack it with pady=8.
        6. Call self.refresh() so the screen loads the file immediately.
        7. Do not pack self.frame here. Return it in a list:
               return [self.frame]

        Beginner tip:
        If refresh() is not written yet, calling it will just do nothing
        because it currently ends with pass.
        """
        pass

    def refresh(self):
        """
        TODO 2: Load the save file and display it.

        Steps:
        1. Load the data:
               self.current_save_data = self._load_save_data()
        2. Turn it into readable text:
               text = self._format_save_data(self.current_save_data)
        3. If self.saved_text is None, return. This means create_frame()
           has not been called yet.
        4. Make the text area editable, clear it, insert the text, then make
           it read-only again:
               self.saved_text.config(state=tk.NORMAL)
               self.saved_text.delete("1.0", tk.END)
               self.saved_text.insert(tk.END, text)
               self.saved_text.config(state=tk.DISABLED)

        Call this method whenever the Saved screen is opened so new saves
        appear without restarting the app.
        """
        pass

    def _load_save_data(self):
        """
        TODO 3: Read the JSON save file safely.

        Steps:
        1. Try to open self.save_file in read mode with encoding="utf-8".
        2. Use json.load(file) to turn the file into a dictionary.
        3. Return the dictionary.
        4. If the file does not exist, catch FileNotFoundError and return:
               {
                   "words": [],
                   "flashcards": [],
                   "scores": []
               }
        5. If the file is empty or broken JSON, catch json.JSONDecodeError
           and return the same empty dictionary.

        Beginner tip:
        Do not call SaveDetails._load_save_file() here. It starts with an
        underscore, which means it is private to that class. Reading the file
        directly with json is short and clear.

        Do not call file.close() yourself. The with block closes the file.
        """
        pass

    def _format_save_data(self, save_data):
        """
        TODO 4: Turn the save dictionary into readable text.

        Keep this simple. Do not design a perfect layout.

        Suggested steps:
        1. If save_data is not a dictionary, return "Nothing saved yet."
        2. Start with an empty list of lines:
               lines = []
        3. Loop through the three section names in this order:
               for section_name in ["words", "flashcards", "scores"]:
        4. For each section, add a heading:
               lines.append(section_name.title())
        5. Get the items safely:
               items = save_data.get(section_name, [])
        6. If items is empty, add "  (empty)" and continue to the next section.
        7. For each item in items, add the item as readable JSON:
               lines.append(json.dumps(item, indent=2))
        8. After the loops, if lines is empty, return "Nothing saved yet."
           Otherwise return "\n".join(lines).

        json.dumps(item, indent=2) is enough for this first version. It shows
        the dates, details, scores, and totals without writing a formatter for
        every possible key.

        Beginner tip:
        The "continue" keyword skips the rest of the loop for an empty section
        and moves to the next section name.
        """
        pass


"""
    CONNECTING IT TO THE APP LATER

    When this screen is done, add SavedGUI to gui/__init__.py so main.py can
    use gui.SavedGUI, the same way BaseGUI, CardGUI, and EntryGUI are listed
    there.

    For this task, do not edit main.py or gui/__init__.py yet.
"""
