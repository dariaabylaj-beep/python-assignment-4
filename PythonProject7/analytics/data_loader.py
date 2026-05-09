import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        with open(self.filename, encoding="utf-8") as file:
            self.students = list(csv.DictReader(file))
        print(f"Loaded {len(self.students)} students")

    def preview(self):
        print("First 5 rows:")
        for student in self.students[:5]:
            print(student)