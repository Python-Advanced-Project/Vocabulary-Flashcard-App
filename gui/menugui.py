import tkinter as tk


class MenuGUI:
    """A collapsible top menu with Search, Quiz, and Saved buttons."""

    def __init__(self, root, on_search=None, on_quiz=None, on_saved=None) -> None:
        self.root = root
        # Callbacks come from main.py so the menu only requests screen changes.
        self.on_search = on_search
        self.on_quiz = on_quiz
        self.on_saved = on_saved

        self.is_open = True
        self.menu_frame = None
        self.button_frame = None

    def create_menu(self) -> list[tk.Frame]:
        # Step 1 - Outer menu frame (not packed here so main.py controls it).
        self.menu_frame = tk.Frame(self.root, bg="lightgray")

        # Step 2 - Toggle button (always visible, even when menu is collapsed).
        toggle_button = tk.Button(
            self.menu_frame, text="Menu", command=self.toggle_menu
        )
        toggle_button.pack(fill=tk.X)

        # Step 3 - Button area. Kept in its own frame so toggle_menu() can hide
        # and show just these buttons.
        self.button_frame = tk.Frame(self.menu_frame)

        # Step 4 - The three screen buttons.
        search_button = tk.Button(
            self.button_frame, text="Search", command=self.on_search
        )
        search_button.pack(fill=tk.X, pady=4)

        quiz_button = tk.Button(self.button_frame, text="Quiz", command=self.on_quiz)
        quiz_button.pack(fill=tk.X, pady=4)

        saved_button = tk.Button(self.button_frame, text="Saved", command=self.on_saved)
        saved_button.pack(fill=tk.X, pady=4)

        # Step 5 - Pack the button area.
        self.button_frame.pack(fill=tk.X)

        # Step 6 - Start with the menu collapsed. is_open begins True, so
        # toggle_menu() hides the button area and flips the flag.
        self.toggle_menu()

        # Step 7 - Return the frame in a list to match the other GUI helpers.
        return [self.menu_frame]

    def toggle_menu(self):
        if self.is_open:
            # Hiding (not destroying) keeps the buttons and their callbacks.
            self.button_frame.pack_forget()
            self.is_open = False
        else:
            self.button_frame.pack(fill=tk.X)
            self.is_open = True
