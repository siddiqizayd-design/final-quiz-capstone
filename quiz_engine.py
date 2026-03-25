import json
import os

class QuizEngine:
    def __init__(self, file_path):
        self.file_path = file_path
        self.questions = self.load_questions()

    def load_questions(self):
        if not os.path.exists(self.file_path):
            print(f"Error: {self.file_path} not found.")
            return []
        with open(self.file_path, 'r') as f:
            return json.load(f)

    def check_answer(self, user_answer, correct_answer):
        return user_answer.strip().lower() == correct_answer.lower()
