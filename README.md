# Text File Word Counter

A small Tkinter application that counts how many words separated by spaces are
contained in a user-selected text file.

## Features

- Simple GUI with a button to pick a text file.
- Counts only English words separated by space characters, ignoring empty
  segments created by consecutive spaces.
- Displays the result directly in the window.

## Requirements

- Python 3.9 or later.
- Tkinter (ships with the standard Python distribution on Windows).
- [PyInstaller](https://pyinstaller.org/en/stable/) if you want to produce a
  standalone Windows executable.

Install the optional build dependency with:

```bash
pip install pyinstaller
```

## Running the App (Python script)

1. Ensure Python is installed and available on your PATH.
2. Run the application:

   ```bash
   python word_counter_app.py
   ```

3. Click **Select Text File**, choose the `.txt` file you want to analyse, and
   read the word count displayed in the window.

## Building a Windows `.exe`

1. Open a terminal on Windows where Python and PyInstaller are available.
2. From the repository directory, run:

   ```bash
   pyinstaller --onefile --noconsole word_counter_app.py
   ```

3. After PyInstaller finishes, the executable will be created at
   `dist/word_counter_app.exe`.
4. Double-click the generated `.exe` to launch the GUI on Windows.

## Running Tests

The tests validate the word counting helper function and file reading logic.
Execute them with:

```bash
pytest
```
