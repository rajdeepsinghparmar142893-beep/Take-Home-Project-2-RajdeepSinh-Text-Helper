# Text File Analyzer

A beginner-friendly, menu-driven Python mini project that reads text files without modifying them, creates backups, performs word analysis, extracts email IDs, and saves timestamped reports.

## Run the application

1. Open a terminal in this project folder.
2. Run `python main.py`.
3. Use `sample.txt` to try every analysis option.

Choose `0` to exit. All backups are saved in `backup/`; timestamped reports are saved in `reports/`. The original input file is only read, never changed.

## Counting rules

- Words are case-insensitive.
- Punctuation around words is ignored.
- Email addresses are removed before words are counted.
- Character counts include spaces and newline characters.

An empty file is rejected for analysis with a clear message. Missing files and invalid menu choices are handled without stopping the menu.

## Project files

- `main.py` — menu and user interaction.
- `analyzer.py` — `TextAnalyzer` class and text analysis.
- `file_handler.py` — safe file reading, backup, and report saving.
- `sample.txt` — example input with repeated words and email IDs.
- `backup/` — sample input backup.
- `reports/` — generated timestamped analysis report.
- `screenshots/` — screenshots of the application output.
- `project_report.md` — project objective, method, results, and conclusion.
