import json
from abc import ABC, abstractmethod


# -----------------------------
# Base Question (Polymorphic)
# -----------------------------
class Question(ABC):
    def __init__(self, prompt):
        self.prompt = prompt

    @abstractmethod
    def is_correct(self, user_answer):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    @staticmethod
    @abstractmethod
    def from_dict(data):
        pass


# -----------------------------
# Multiple-Choice Question
# -----------------------------
class MCQQuestion(Question):
    def __init__(self, prompt, options, answer_index):
        super().__init__(prompt)
        self.options = options
        self.answer_index = answer_index

    def is_correct(self, user_answer):
        return user_answer == self.answer_index

    def to_dict(self):
        return {
            "type": "mcq",
            "prompt": self.prompt,
            "options": self.options,
            "answer_index": self.answer_index
        }

    @staticmethod
    def from_dict(data):
        return MCQQuestion(
            prompt=data["prompt"],
            options=data["options"],
            answer_index=data["answer_index"]
        )


# -----------------------------
# True/False Question
# -----------------------------
class TrueFalseQuestion(Question):
    def __init__(self, prompt, answer_bool):
        super().__init__(prompt)
        self.answer_bool = answer_bool

    def is_correct(self, user_answer):
        return bool(user_answer) == self.answer_bool

    def to_dict(self):
        return {
            "type": "truefalse",
            "prompt": self.prompt,
            "answer_bool": self.answer_bool
        }

    @staticmethod
    def from_dict(data):
        return TrueFalseQuestion(
            prompt=data["prompt"],
            answer_bool=data["answer_bool"]
        )


# -----------------------------
# Quiz class
# -----------------------------
class Quiz:
    def __init__(self, title):
        self.title = title
        self.questions = []

    def add_question(self, q):
        self.questions.append(q)

    def take(self, answers):
        """answers = list of user answers, matched by index"""
        score = 0
        feedback = []

        for q, ans in zip(self.questions, answers):
            correct = q.is_correct(ans)
            score += int(correct)
            feedback.append("Correct!" if correct else "Incorrect.")

        return score, feedback

    # -------------------------
    # Serialization
    # -------------------------
    def to_dict(self):
        return {
            "title": self.title,
            "questions": [q.to_dict() for q in self.questions]
        }

    def save(self, filename):
        with open(filename, "w") as f:
            json.dump(self.to_dict(), f, indent=4)

    @staticmethod
    def load(filename):
        with open(filename, "r") as f:
            data = json.load(f)

        quiz = Quiz(data["title"])
        for qdata in data["questions"]:
            if qdata["type"] == "mcq":
                quiz.add_question(MCQQuestion.from_dict(qdata))
            elif qdata["type"] == "truefalse":
                quiz.add_question(TrueFalseQuestion.from_dict(qdata))
        return quiz


# -----------------------------
# Example usage
# -----------------------------
if __name__ == "__main__":
    quiz = Quiz("General Knowledge")

    q1 = MCQQuestion(
        "What is the capital of France?",
        ["Berlin", "London", "Paris", "Rome"],
        2
    )

    q2 = TrueFalseQuestion(
        "The Earth is flat.",
        answer_bool=False
    )

    quiz.add_question(q1)
    quiz.add_question(q2)

    # Example user answers
    user_answers = [2, False]
    score, feedback = quiz.take(user_answers)

    print("Score:", score)
    print("Feedback:", feedback)

    # Save quiz to file
    quiz.save("my_quiz.json")

    # Load quiz from file
    loaded_quiz = Quiz.load("my_quiz.json")
    print("Loaded Quiz Title:", loaded_quiz.title)
