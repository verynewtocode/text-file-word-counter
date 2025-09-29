"""Text File Word Counter GUI application.

This script provides a simple Tkinter GUI that lets the user select a text
file and counts the number of words separated by spaces in that file.
"""
from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox


def count_words_by_space(text: str) -> int:
    """Count words in *text* separated strictly by single spaces."""

    # Split using the space character to satisfy the project requirements.
    return sum(1 for segment in text.split(" ") if segment)


def count_words_in_file(path: Path) -> int:
    """Read *path* and return the number of space-separated words."""

    text = path.read_text(encoding="utf-8")
    return count_words_by_space(text)


class WordCounterApp:
    """Tkinter application for counting words in a user-selected file."""

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Text File Word Counter")
        self.root.geometry("400x200")

        self._create_widgets()

    def _create_widgets(self) -> None:
        """Create the main window widgets."""

        heading = tk.Label(
            self.root,
            text="Text File Word Counter",
            font=("Segoe UI", 16, "bold"),
        )
        heading.pack(pady=(20, 10))

        instructions = tk.Label(
            self.root,
            text="Select a .txt file to count how many words it contains.",
        )
        instructions.pack(pady=(0, 20))

        select_button = tk.Button(
            self.root,
            text="Select Text File",
            command=self.open_file_dialog,
            width=20,
        )
        select_button.pack(pady=(0, 10))

        self.result_label = tk.Label(self.root, text="No file selected yet.")
        self.result_label.pack(pady=(10, 0))

    def open_file_dialog(self) -> None:
        """Prompt the user to select a text file and display the word count."""

        file_path = filedialog.askopenfilename(
            title="Open text file",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
        )
        if not file_path:
            return

        try:
            count = count_words_in_file(Path(file_path))
        except OSError as exc:  # Handles issues such as permissions or encoding
            messagebox.showerror("Error", f"Failed to read file:\n{exc}")
            return

        self.result_label.config(text=f"Word count: {count}")

    def run(self) -> None:
        """Start the Tkinter event loop."""

        self.root.mainloop()


def main() -> None:
    app = WordCounterApp()
    app.run()


if __name__ == "__main__":
    main()
