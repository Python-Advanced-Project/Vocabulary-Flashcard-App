import tkinter as tk


class BaseGUI:
    """Create the shared root window that holds every screen."""

    def __init__(self) -> None:
        self.root_window = tk.Tk()

        self.root_window.title("Vocabulary Builder")
        self.root_window.geometry("960x960")

        # Weight=1 lets the single grid cell stretch when the window resizes,
        # so screens that use grid can fill the available space.
        self.root_window.rowconfigure(0, weight=1)
        self.root_window.columnconfigure(0, weight=1)

    def create_window(self) -> tk.Tk:
        # Return the root so main.py can pass it to all the other GUI classes.
        return self.root_window
