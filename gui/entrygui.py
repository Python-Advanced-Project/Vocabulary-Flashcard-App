import tkinter as tk

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class EntryGUI             -> Creates and adds entry field, allows returning the entry when needed
"""


class EntryGUI:
    def __init__(self, root, function) -> None:
        self.root = root
        self.entry = tk.StringVar()
        self.function = function

    """TODO: Create an entry widget for the app UI
        Return the root tkinter entry widget.
        Can also be called to return the entry in some
        specific entry
    """

    def create_entry(self, button_text) -> list:
        frame = tk.Frame(self.root, width=360, height=72, bd=2)
        entry = tk.Entry(frame, textvariable=self.entry)
        entry.pack(side=tk.LEFT, padx=4, pady=4)
        button = tk.Button(frame, text=button_text, command=self.submit_entry)
        button.pack(side=tk.LEFT, padx=4, pady=4)
        entry.bind("<Return>", self.submit_entry)

        return [entry, button, frame]

    def submit_entry(self, event=None):
        entry = self.entry.get()
        self.function(entry.lower())
