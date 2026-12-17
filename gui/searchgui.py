import tkinter as tk


class SearchGUI:
    """Display search results and let the user save or open a flashcard.

    This screen only displays data and calls callbacks supplied by main.py. It
    does not call the dictionary/Gemini APIs or write the save file itself.
    """

    def __init__(self, root, on_save=None, on_flashcard=None) -> None:
        self.root = root
        # Callbacks let main.py handle saving and flashcard creation while this
        # class stays focused on the UI.
        self.on_save = on_save
        self.on_flashcard = on_flashcard

        self.frame = None
        self.results_text = None
        self.button_frame = None
        self.save_button = None
        self.flashcard_button = None
        # Holds the details for the currently displayed result so the Save and
        # Flashcard buttons know what to act on.
        self.current_details = None

    def create_frame(self) -> list[tk.Frame]:
        self.frame = tk.Frame(self.root)

        title = tk.Label(self.frame, text="Vocabulary Search", font=("Arial", 24))
        title.pack(pady=8)

        # A Text widget can wrap long results and be fully replaced with one
        # delete+insert, unlike a Label whose text is harder to lay out.
        self.results_text = tk.Text(self.frame, height=24, width=72, wrap=tk.WORD)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        # Start read-only so users cannot type into the results area.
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

    def add_frame(self, frames):
        """Pack a single widget or a list of widgets with padding."""
        if not isinstance(frames, list):
            frames.pack(padx=12, pady=12)
            return

        for item in frames:
            item.pack(padx=24, pady=24)

    def show_results(self, details):
        """Show one combined details dictionary in the results area."""
        # Store the details even before checking the widget, so the buttons
        # have the latest data once the screen exists.
        self.current_details = details
        if self.results_text is None:
            return

        if not details:
            text = "No results yet."
        else:
            text = self._format_details(details)

        # Tkinter Text widgets must be NORMAL while editing, then DISABLED
        # again to keep them read-only for the user.
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, text)
        self.results_text.config(state=tk.DISABLED)

    def show_error(self, message):
        """Display an error message and clear any stale result details."""
        # Clear current_details so Save/Flashcard cannot act on old results.
        self.current_details = None
        if self.results_text is None:
            return

        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, message)
        self.results_text.config(state=tk.DISABLED)

    def show_loading(self, message="Searching..."):
        """Show a loading message while the blocking API calls run."""
        if self.results_text is None:
            return

        self.current_details = None
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, message)
        self.results_text.config(state=tk.DISABLED)

        # Force the text to appear before the blocking API calls start.
        self.results_text.update_idletasks()

    def _format_details(self, details):
        """Turn the flat details dictionary into readable text lines."""
        if not isinstance(details, dict):
            return "No results yet."

        lines = []

        if "word" in details:
            lines.append("Word: " + str(details["word"]))

        # Only show phonetic if it has a value.
        if details.get("phonetic"):
            lines.append("Phonetic: " + str(details["phonetic"]))

        # Loop over every key instead of writing one if-statement per field, so
        # new dictionary/Gemini keys are displayed automatically.
        for key, value in details.items():
            # These keys are shown elsewhere or belong to the quiz/save screens.
            if key in ["word", "phonetic", "day", "date", "time", "questions"]:
                continue
            # Skip empty strings/lists/None so the output stays clean.
            if not value:
                continue

            # "noun_definition" -> "Noun Definition"
            label = key.replace("_", " ").title()

            if isinstance(value, list):
                # Join list values (examples, synonyms, etc.) into one line.
                parts = []
                for item in value:
                    parts.append(str(item))
                value = ", ".join(parts)
            else:
                value = str(value)

            lines.append(label + ": " + value)

        # Blank lines between entries make the text easier to scan.
        return "\n\n".join(lines)

    def _handle_save(self):
        # Do nothing if main.py did not provide a save callback or there is no
        # current result to save.
        if self.on_save is None:
            return
        if self.current_details is None:
            return
        self.on_save(self.current_details)

    def _handle_flashcard(self):
        # Same guards as _handle_save; main.py opens the flashcard window.
        if self.on_flashcard is None:
            return
        if self.current_details is None:
            return
        self.on_flashcard(self.current_details)
