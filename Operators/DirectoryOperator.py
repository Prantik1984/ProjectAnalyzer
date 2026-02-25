from pathlib import Path
import yaml

class DirectoryOperator:
    def __init__(self, folder):
        self.folder = folder

    def scan_codefiles(self):
        ignore_dirs,allowed_extensions = self.load_ignore_values()
        root_path = Path(self.folder)

        for file in root_path.rglob("*"):
            if any(part in ignore_dirs for part in file.parts):
                continue

            if not file.is_file():
                continue

            if file.suffix.lower() not in allowed_extensions:
                continue

            # reads the content of a code file
            file_path = Path(file)
            content = file_path.read_text(encoding="utf-8")


    def load_ignore_values(self,path="config.yaml"):
        """
        :return: the ignored directories list
        """
        with open(path, "r") as f:
            config = yaml.safe_load(f) or {}

        ignore_dirs = set(config.get("ignore_dirs", []))
        allowed_ext = set(config.get("allowed_extensions", []))
        return ignore_dirs, allowed_ext