"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: MenuGUI.create_menu   -> Builds and returns the side menu frame.
    TODO 2: MenuGUI.toggle_menu   -> Expands and collapses the menu buttons.

    The menu is the small panel beside the main content. It holds buttons for
    Search, Quiz, and Saved, plus a "Menu" button that opens and closes it.
"""

import tkinter as tk


class MenuGUI:
    """
    What this class is for
    ----------------------
    This class builds the small side menu that sits next to the main content.
    It has one button for each screen (Search, Quiz, Saved) and a toggle button
    that opens and closes the menu.

    Keep it simple:
    - Do not create the Search, Quiz, or Saved screens here.
    - Do not change main.py for this task.
    - Only build the menu frame and its buttons.

    How it will be used later
    -------------------------
    menu = MenuGUI(root, on_search=show_search, on_quiz=show_quiz, on_saved=show_saved)
    frames = menu.create_menu()
    base_gui.add_frame(frames)

    The three callbacks are optional. If one is None, that button simply does
    nothing for now. This lets the menu work before the other screens exist.
    """

    def __init__(self, root, on_search=None, on_quiz=None, on_saved=None) -> None:
        """
        Store the things the menu needs.

        root:        the tkinter window (or frame) the menu will live in.
        on_search:   function to call when the Search button is clicked.
        on_quiz:     function to call when the Quiz button is clicked.
        on_saved:    function to call when the Saved button is clicked.

        Also create these attributes:
        self.is_open      -> True at the start, because the menu starts open.
        self.menu_frame   -> None for now; create_menu() will fill it in.
        self.button_frame -> None for now; create_menu() will fill it in.
        """
        self.root = root
        self.on_search = on_search
        self.on_quiz = on_quiz
        self.on_saved = on_saved

        self.is_open = True
        self.menu_frame = None
        self.button_frame = None

    def create_menu(self) -> list[tk.Frame]:
        """
        TODO 1: Build the menu frame and return it.

        Follow these steps in order. Each step is small on purpose.

        Step 1 - Create the outer menu frame.
            self.menu_frame = tk.Frame(self.root, bg="lightgray")
            Do not pack it here. The caller will pack it, just like
            CardGUI.create_flashcard() returns frames and main.py packs them.

        Step 2 - Create the toggle button.
            Put a button inside self.menu_frame with the text "Menu".
            When it is clicked it must call self.toggle_menu.
            Pack it at the top with fill=tk.X.

        Step 3 - Create the button area.
            self.button_frame = tk.Frame(self.menu_frame)
            This frame holds the three screen buttons so we can hide and show
            all of them at once.

        Step 4 - Create the three buttons.
            Make three tk.Button widgets inside self.button_frame:
                "Search" -> command=self.on_search
                "Quiz"   -> command=self.on_quiz
                "Saved"  -> command=self.on_saved
            Pack each one with fill=tk.X and pady=4 so they stack vertically.
            A command of None is allowed in tkinter, so an empty callback
            will not crash the app.

        Step 5 - Pack the button area.
            self.button_frame.pack(fill=tk.X)

        Step 6 - Return the frame in a list.
            return [self.menu_frame]

            It must be a list because BaseGUI.add_frame() expects a list of
            frames, the same way CardGUI returns [front, back].

        Beginner tips:
        - Use only tkinter here. No other imports are needed.
        - Keep the attribute names exactly as written above so toggle_menu()
          can find them.
        - Do not call self.menu_frame.pack() inside this method.
        - Do not use loops or extra helper classes. Three buttons are small
          enough to write out one by one.
        """
        pass

    def toggle_menu(self):
        """
        TODO 2: Open and close the button area.

        This method is called by the "Menu" button.

        If self.is_open is True:
            - call self.button_frame.pack_forget()
            - set self.is_open = False
        Otherwise:
            - call self.button_frame.pack(fill=tk.X)
            - set self.is_open = True

        That is the whole expand/collapse feature. Do not destroy the buttons;
        just hide and show them so they keep working.
        """
        pass


"""
    CONNECTING IT TO THE APP LATER

    When the other screens are ready, add MenuGUI to gui/__init__.py so the
    rest of the project can use gui.MenuGUI, the same way BaseGUI, CardGUI,
    and EntryGUI are listed there.

    To make it sit beside the content instead of above it, pack the menu frame
    with side=tk.LEFT and fill=tk.Y when main.py is wired up.

    For this task, do not edit gui/__init__.py or main.py. This note is only
    a reminder for the next step.
"""
