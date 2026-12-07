"""Safe file operations used by the Text File Analyzer application."""

import shutil
from pathlib import Path


class FileHandler:
    """Read files and create copies without ever changing the source file."""

    def __init__(self, project_folder):
        self.project_folder = Path(project_folder)
        self.backup_folder = self.project_folder / "backup"
        self.reports_folder = self.project_folder / "reports"
        self.backup_folder.mkdir(exist_ok=True)
        self.reports_folder.mkdir(exist_ok=True)

    def resolve_input_file(self, filename):
        """Accept a path, or look for a simple filename in the project folder."""
        path = Path(filename.strip())
        if not path.is_absolute() and not path.exists():
            path = self.project_folder / path
        return path

    def read_text(self, filename):
        """Read UTF-8 text and raise clear built-in errors for the caller."""
        path = self.resolve_input_file(filename)
        with path.open("r", encoding="utf-8") as input_file:
            return input_file.read(), path

    def create_backup(self, source_filename, backup_filename):
        """Copy a source text file to backup/ unless an explicit path is supplied."""
        source_path = self.resolve_input_file(source_filename)
        destination = Path(backup_filename.strip())
        if not destination.is_absolute():
            destination = self.backup_folder / destination.name
        if destination.resolve() == source_path.resolve():
            raise ValueError("Backup filename must be different from the original file.")
        shutil.copy2(source_path, destination)
        return destination

    def save_report(self, report_text, report_filename):
        """Save a report in reports/ and return its path."""
        destination = self.reports_folder / Path(report_filename).name
        with destination.open("w", encoding="utf-8") as report_file:
            report_file.write(report_text)
        return destination
