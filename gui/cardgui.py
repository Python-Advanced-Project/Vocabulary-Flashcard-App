import tkinter as tk


class CardGUI:
    """Show a two-sided flashcard: word on the front, details on the back."""

    # Keep colours and card size in one place so the front and back match.
    FRONT_BG = "#1f3b57"
    BACK_BG = "#fdf6e3"
    CARD_WIDTH = 460
    CARD_HEIGHT = 320

    def __init__(self, root, details=None) -> None:
        self.root = root
        # Fall back to an empty dict so .get() calls below are always safe.
        self.details = details if isinstance(details, dict) else {}

        # Frames are created later in create_flashcard(); None means "not built".
        self.front = None
        self.back = None
        self.showing_front = True

    def _format_back_text(self):
        """Build the multi-line text shown on the back of the card."""
        lines = []

        explanation = self.details.get("explanation")
        if explanation:
            lines.append("Explanation: " + str(explanation))

        # Every part of speech is stored as a "<pos>_definition" key. Loop over
        # them instead of hardcoding noun/verb/etc., so new parts of speech
        # appear automatically.
        for key, value in self.details.items():
            if key.endswith("_definition") and value:
                # "noun_definition" -> "Noun"
                label = key.replace("_definition", "").replace("_", " ").title()
                lines.append(label + ": " + str(value))

        examples = self.details.get("examples")
        if examples:
            lines.append("Examples:")
            # Examples are normally a list, but handle a single string too in
            # case an older/corrupt save file contains one.
            if isinstance(examples, list):
                for example in examples:
                    lines.append("  - " + str(example))
            else:
                lines.append("  - " + str(examples))

        tricks = self.details.get("tricks")
        if tricks:
            lines.append("Memory Trick: " + str(tricks))

        # If none of the known fields were present, show a helpful message.
        if not lines:
            return "No details saved for this word."

        # Blank lines between sections make the card easier to read.
        return "\n\n".join(lines)

    def create_flashcard(self, parent=None) -> list[tk.Frame]:
        """Create the front and back frames and return them in a list."""
        # Allow the card to be built inside a Toplevel window or another parent.
        parent = parent if parent is not None else self.root
        # Defaults keep the card usable even if some details are missing.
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
        # Stop Tkinter from shrinking the frame to fit its contents, so every
        # card keeps the same fixed size.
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
            # Wrap long words/phrases so they stay inside the fixed card width.
            wraplength=400,
            justify=tk.CENTER,
        )
        word_label.pack(pady=8)

        # Only add the phonetic label when there is something to show.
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
        # Expand so the text fills the remaining space between title and button.
        back_text.pack(padx=20, pady=4, fill=tk.BOTH, expand=True)

        back_flip_button = tk.Button(
            self.back,
            text="Flip Back",
            command=self.flip,
            width=12,
        )
        back_flip_button.pack(side=tk.BOTTOM, pady=12)

        # Return both frames; the caller decides which one to pack.
        return [self.front, self.back]

    def flip(self):
        """Switch between the front and back of the card."""
        # Ignore clicks before the card frames have been created.
        if self.front is None or self.back is None:
            return

        # pack_forget hides a widget without destroying it, so the card can be
        # flipped back and forth without rebuilding its contents.
        if self.showing_front:
            self.front.pack_forget()
            self.back.pack(padx=24, pady=24)
            self.showing_front = False
        else:
            self.back.pack_forget()
            self.front.pack(padx=24, pady=24)
            self.showing_front = True

    def open_flashcard(self):
        """Open this flashcard in its own pop-up window."""
        window = tk.Toplevel(self.root)
        window.title("Flashcard - " + str(self.details.get("word", "")))
        window.configure(bg="#20242b")
        # Fixed size keeps the card layout from shifting.
        window.resizable(False, False)

        self.create_flashcard(window)
        # Always start a newly opened card on the front side.
        self.showing_front = True
        self.front.pack(padx=24, pady=24)

        return window
