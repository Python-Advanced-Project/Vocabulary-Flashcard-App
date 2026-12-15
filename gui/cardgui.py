import tkinter as tk

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class CardGUI             -> Creates and returns a flashcard frame using tkinter
"""


class CardGUI:
    def __init__(self, root, details=None) -> None:
        self.root = root
        self.details = details

    def create_flashcard(self) -> list[tk.Frame]:

        front = tk.Frame(
            self.root, bg="lightblue", width=360, height=240, relief=tk.RAISED
        )
        back = tk.Frame(self.root, bg="red", width=360, height=240, relief=tk.RIDGE)

        return [front, back]

    """TODO: Create a styled flashcard front and back
        Return a list of the front and back of the
        flashcard.
    """
