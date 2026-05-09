import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
        else:
            print("File not found")

    def create_output_folder(self):
        os.makedirs("output", exist_ok=True)
        print("Output folder ready")