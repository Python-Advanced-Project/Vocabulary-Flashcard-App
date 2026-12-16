import tkinter as tk

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class BaseGUI             -> Creates and the root window using tkinter
"""


class BaseGUI:
    def __init__(self) -> None:
        self.root_window = tk.Tk()

        self.root_window.title("Vocabulary Builder")
        self.root_window.geometry("960x960")

        self.root_window.rowconfigure(0, weight=1)
        self.root_window.columnconfigure(0, weight=1)

    """TODO: Create the base window for the app UI
        Return the root tkinter window
    """

    def create_window(self) -> tk.Tk:
        return self.root_window

    def add_frame(self, frames):
        if not isinstance(frames, list):
            frames.pack(padx=12, pady=12)
            return

        for item in frames:
            item.pack(padx=24, pady=24)
