"""Menu-driven Text File Analyzer mini project."""

from datetime import datetime
from pathlib import Path

from analyzer import TextAnalyzer
from file_handler import FileHandler


PROJECT_FOLDER = Path(__file__).resolve().parent
file_handler = FileHandler(PROJECT_FOLDER)


def read_and_analyze(filename):
    """Load a file, reject empty files, and return its path and analyzer."""
    text, path = file_handler.read_text(filename)
    if not text.strip():
        raise ValueError("The file is empty. Please choose a file with text.")
    return path, TextAnalyzer(text)


def print_pairs(pairs):
    for word, count in pairs:
        print(f"{word}: {count}")


def create_report(filename, analyzer):
    """Build the timestamped analysis report text."""
    statistics = analyzer.statistics()
    timestamp = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    lines = [
        "TEXT FILE ANALYZER REPORT",
        "=" * 30,
        f"Input filename: {filename}",
        f"Date and time: {timestamp}",
        "",
        "FILE STATISTICS",
        f"Lines: {statistics['lines']}",
        f"Words: {statistics['words']}",
        f"Characters (including spaces and newlines): {statistics['characters']}",
        "",
        "UNIQUE WORDS (ALPHABETICAL)",
        ", ".join(analyzer.unique_words()) or "None",
        "",
        "WORD FREQUENCIES",
    ]
    lines.extend(f"{word}: {count}" for word, count in analyzer.word_frequencies())
    lines.extend(["", "TOP 5 MOST FREQUENT WORDS"])
    lines.extend(f"{word}: {count}" for word, count in analyzer.top_five_words())
    lines.extend(["", "EMAIL IDS"])
    lines.extend(analyzer.emails or ["None"])
    return "\n".join(lines) + "\n"


def ask_filename():
    return input("Enter filename (for example, sample.txt): ").strip()


def main():
    """Run the numbered application menu until the user chooses Exit."""
    current_filename = ""
    print("Welcome to Text File Analyzer")

    while True:
        print("\n1. Display File\n2. Backup File\n3. File Statistics\n4. Unique Words")
        print("5. Word Frequency\n6. Search a Word\n7. Extract Email IDs\n8. Save Report\n0. Exit")
        choice = input("Enter your choice (0-8): ").strip()

        try:
            if choice == "1":
                current_filename = ask_filename()
                text, path = file_handler.read_text(current_filename)
                if not text.strip():
                    raise ValueError("The file is empty. There is nothing to display.")
                print(f"\nContents of {path.name}:\n{'-' * 30}\n{text}")
            elif choice == "2":
                source = ask_filename()
                backup_name = input("Enter backup filename (for example, sample_backup.txt): ").strip()
                if not backup_name:
                    raise ValueError("Backup filename cannot be empty.")
                backup_path = file_handler.create_backup(source, backup_name)
                print(f"Backup created successfully: {backup_path}")
            elif choice in {"3", "4", "5", "6", "7", "8"}:
                filename = ask_filename() or current_filename
                if not filename:
                    raise ValueError("Please enter a filename first.")
                path, analyzer = read_and_analyze(filename)
                current_filename = str(path)
                if choice == "3":
                    stats = analyzer.statistics()
                    print(f"Lines: {stats['lines']}\nWords: {stats['words']}\nCharacters: {stats['characters']}")
                elif choice == "4":
                    print("Unique words:")
                    print(", ".join(analyzer.unique_words()))
                elif choice == "5":
                    print("Word frequencies:")
                    print_pairs(analyzer.word_frequencies())
                    print("Top 5 most frequent words:")
                    print_pairs(analyzer.top_five_words())
                elif choice == "6":
                    word = input("Enter the word to search: ").strip()
                    print(f"'{word}' occurs {analyzer.search_word(word)} time(s).")
                elif choice == "7":
                    print("Email IDs found:")
                    print("\n".join(analyzer.emails) if analyzer.emails else "No email IDs found.")
                else:
                    report = create_report(path.name, analyzer)
                    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    report_path = file_handler.save_report(report, f"report_{stamp}.txt")
                    print(f"Report saved successfully: {report_path}")
            elif choice == "0":
                print("Thank you for using Text File Analyzer. Goodbye!")
                break
            else:
                print("Invalid menu choice. Please enter a number from 0 to 8.")
        except FileNotFoundError:
            print("File not found. Please check the filename and try again.")
        except UnicodeDecodeError:
            print("This file is not valid UTF-8 text. Please choose a text file.")
        except (OSError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
