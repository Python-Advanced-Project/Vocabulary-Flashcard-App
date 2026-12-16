import tkinter as tk

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class CardGUI             -> Creates and returns a flashcard frame using tkinter
"""


class CardGUI:
    FRONT_BG = "#1f3b57"
    BACK_BG = "#fdf6e3"
    CARD_WIDTH = 460
    CARD_HEIGHT = 320

    def __init__(self, root, details=None) -> None:
        self.root = root
        self.details = details if isinstance(details, dict) else {}

        self.window = None
        self.front = None
        self.back = None
        self.showing_front = True

    def _format_back_text(self):
        lines = []

        explanation = self.details.get("explanation")
        if explanation:
            lines.append("Explanation: " + str(explanation))

        for key, value in self.details.items():
            if key.endswith("_definition") and value:
                label = key.replace("_definition", "").replace("_", " ").title()
                lines.append(label + ": " + str(value))

        examples = self.details.get("examples")
        if examples:
            lines.append("Examples:")
            if isinstance(examples, list):
                for example in examples:
                    lines.append("  - " + str(example))
            else:
                lines.append("  - " + str(examples))

        tricks = self.details.get("tricks")
        if tricks:
            lines.append("Memory Trick: " + str(tricks))

        if not lines:
            return "No details saved for this word."

        return "\n\n".join(lines)

    def create_flashcard(self, parent=None) -> list[tk.Frame]:
        parent = parent if parent is not None else self.root
        word = str(self.details.get("word", "Word"))
        phonetic = self.details.get("phonetic", "")

        self.front = tk.Frame(
            parent,
            bg=self.FRONT_BG,
            width=self.CARD_WIDTH,
            height=self.CARD_HEIGHT,
            relief=tk.RIDGE,
            bd=2,
        )
        self.front.pack_propagate(False)

        front_title = tk.Label(
            self.front,
            text="WORD",
            bg=self.FRONT_BG,
            fg="#8fa3b8",
            font=("Arial", 10, "bold"),
        )
        front_title.pack(pady=(32, 8))

        word_label = tk.Label(
            self.front,
            text=word,
            bg=self.FRONT_BG,
            fg="white",
            font=("Arial", 30, "bold"),
            wraplength=400,
            justify=tk.CENTER,
        )
        word_label.pack(pady=8)

        if phonetic:
            phonetic_label = tk.Label(
                self.front,
                text=str(phonetic),
                bg=self.FRONT_BG,
                fg="#b8c7d9",
                font=("Arial", 12),
            )
            phonetic_label.pack(pady=4)

        front_flip_button = tk.Button(
            self.front,
            text="Flip",
            command=self.flip,
            width=12,
        )
        front_flip_button.pack(side=tk.BOTTOM, pady=20)

        self.back = tk.Frame(
            parent,
            bg=self.BACK_BG,
            width=self.CARD_WIDTH,
            height=self.CARD_HEIGHT,
            relief=tk.RIDGE,
            bd=2,
        )
        self.back.pack_propagate(False)

        back_title = tk.Label(
            self.back,
            text=str(word).title(),
            bg=self.BACK_BG,
            fg="#1f3b57",
            font=("Arial", 14, "bold"),
        )
        back_title.pack(pady=(16, 4))

        back_text = tk.Label(
            self.back,
            text=self._format_back_text(),
            bg=self.BACK_BG,
            fg="#333333",
            font=("Arial", 10),
            wraplength=410,
            justify=tk.LEFT,
            anchor="nw",
        )
        back_text.pack(padx=20, pady=4, fill=tk.BOTH, expand=True)

        back_flip_button = tk.Button(
            self.back,
            text="Flip Back",
            command=self.flip,
            width=12,
        )
        back_flip_button.pack(side=tk.BOTTOM, pady=12)

        return [self.front, self.back]

    def flip(self):
        if self.front is None or self.back is None:
            return

        if self.showing_front:
            self.front.pack_forget()
            self.back.pack(padx=24, pady=24)
            self.showing_front = False
        else:
            self.back.pack_forget()
            self.front.pack(padx=24, pady=24)
            self.showing_front = True

    def open_flashcard(self):
        if self.window is not None and self.window.winfo_exists():
            self.window.lift()
            return self.window

        self.window = tk.Toplevel(self.root)
        self.window.title("Flashcard - " + str(self.details.get("word", "")))
        self.window.configure(bg="#20242b")
        self.window.resizable(False, False)

        self.create_flashcard(self.window)
        self.showing_front = True
        self.front.pack(padx=24, pady=24)

        return self.window
