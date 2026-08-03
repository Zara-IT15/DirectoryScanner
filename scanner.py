import os
from datetime import datetime


class DirectoryScanner:

    def __init__(self, folder):
        self.folder = folder

    def scan_directory(self):

        output = []

        for root, dirs, files in os.walk(self.folder):

            # Skip the .git folder
            if ".git" in dirs:
                dirs.remove(".git")

            output.append(f"\nFolder: {root}")

            # List subfolders
            for d in dirs:
                output.append(f"[DIR] {d}")

            # List files
            for file in files:

                filepath = os.path.join(root, file)

                size = os.path.getsize(filepath)

                extension = os.path.splitext(file)[1]

                modified = datetime.fromtimestamp(
                    os.path.getmtime(filepath)
                ).strftime("%Y-%m-%d %H:%M:%S")

                output.append(
                    f"{file} | Size: {size} bytes | Extension: {extension} | Last Modified: {modified}"
                )

        return output

    def save_to_file(self, data):

        with open("output.txt", "w", encoding="utf-8") as file:

            for line in data:
                file.write(line + "\n")

        print("Results saved to output.txt")


folder = input("Enter folder path: ")

scanner = DirectoryScanner(folder)

result = scanner.scan_directory()

scanner.save_to_file(result)

print("\n".join(result))
              