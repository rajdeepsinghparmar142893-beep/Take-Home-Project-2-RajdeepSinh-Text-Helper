# Mini Project 2: Text File Analyzer

## Objective

This Python application reads and analyzes a text file using a menu-driven interface. It can display a file, create a backup, calculate file statistics, list unique words, calculate frequencies, search for words, extract email IDs, and save a timestamped report.

## Concepts used

- Object-oriented programming: `TextAnalyzer` and `FileHandler` classes.
- Separate user-defined modules: `analyzer.py` and `file_handler.py`.
- Strings, lists, dictionaries (`Counter`), regular expressions, and `datetime`.
- Exception handling for missing files, empty files, invalid choices, and file errors.

## Counting method

The analyzer first extracts email IDs with `re`. It removes these addresses from the text before finding words. Words are converted to lowercase and punctuation is ignored, so `Python`, `PYTHON!`, and `python` are counted as the same word. Character counts use `len(text)`, which includes spaces and newline characters.

## How to run

Run `python main.py` inside the project folder. Enter a filename such as `sample.txt` when prompted.

## Results and testing

The sample input contains repeated words in mixed case, punctuation, and three made-up email IDs. The analyzer excludes email addresses from the word count, counts words case-insensitively, sorts unique words alphabetically, reports frequencies and the five most frequent words, and includes spaces and newlines in the character count. A timestamped report is saved in `reports/`, and the input file remains unchanged when a backup is created.

Validation covers normal input, an empty file, a missing filename, mixed-case and punctuated search terms, email extraction, and invalid menu choices. Choose `0` to exit the menu.

## Conclusion

The project demonstrates modular Python development, file handling, regular expressions, dictionaries, and exception handling in a practical command-line application. Its analysis and report features read the input text without modifying the original file.
