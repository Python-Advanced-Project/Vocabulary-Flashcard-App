import tkinter as tk


class EntryGUI:
    """A reusable text entry row with a button and Enter-key support."""

    def __init__(self, root, function) -> None:
        self.root = root
        # StringVar keeps the Entry widget and submit_entry() in sync.
        self.entry = tk.StringVar()
        # The callback is passed in from main.py so this GUI class does not
        # need to know what happens after the user submits a word.
        self.function = function

    def create_entry(self, button_text) -> list:
        # Fixed frame size and border give the search row a consistent look.
        frame = tk.Frame(self.root, width=360, height=72, bd=2)
        entry = tk.Entry(frame, textvariable=self.entry)
        entry.pack(side=tk.LEFT, padx=4, pady=4)
        button = tk.Button(frame, text=button_text, command=self.submit_entry)
        button.pack(side=tk.LEFT, padx=4, pady=4)
        # Bind Enter so users can submit from the keyboard as well as the button.
        entry.bind("<Return>", self.submit_entry)

        # Return widgets in a fixed order; main.py uses index 2 for the frame.
        return [entry, button, frame]

    def submit_entry(self, event=None):
        # event is optional because a Button command calls this with no
        # arguments, while the "<Return>" binding passes an event object.
        entry = self.entry.get()
        # Lowercase here so lookups and saved-word comparisons are consistent.
        self.function(entry.lower())
