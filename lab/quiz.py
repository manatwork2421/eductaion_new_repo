import random
import csv

# ===============================
# BASE QUESTION CLASS
# ===============================

class Question:
    def __init__(self, qid, prompt, difficulty, topic):
        self.qid = qid
        self.prompt = prompt
        self.difficulty = difficulty   # 1 = Easy, 2 = Medium, 3 = Hard
        self.topic = topic

    def ask(self):
        """Display the prompt (overridden by children)."""
        print(self.prompt)

    def check_answer(self, user_answer):
        """Polymorphic method."""
        raise NotImplementedError


# ===============================
# MCQ QUESTION
# ===============================

class MCQ(Question):
    def __init__(self, qid, prompt, options, answer, difficulty, topic):
        super().__init__(qid, prompt, difficulty, topic)
        self.options = options
        self.answer = answer    # correct option index (1-based)

    def ask(self):
        print(self.prompt)
        for i, opt in enumerate(self.options):
            print(f"{i+1}. {opt}")

    def check_answer(self, user_answer):
        try:
            return int(user_answer) == self.answer
        except:
            return False


# ===============================
# SHORT ANSWER QUESTION
# ===============================

class ShortAnswer(Question):
    def __init__(self, qid, prompt, answer, difficulty, topic):
        super().__init__(qid, prompt, difficulty, topic)
        self.answer = answer.lower().strip()

    def check_answer(self, user_answer):
        return user_answer.lower().strip() == self.answer


# ===============================
# NUMERIC QUESTION
# ===============================

class Numeric(Question):
    def __init__(self, qid, prompt, answer, difficulty, topic):
        super().__init__(qid, prompt, difficulty, topic)
        self.answer = float(answer)

    def check_answer(self, user_answer):
        try:
            return float(user_answer) == self.answer
        except:
            return False


# ===============================
# QUESTION BANK
# ===============================

class QuestionBank:
    def __init__(self):
        self.questions = []

    def add(self, q):
        self.questions.append(q)

    def get_by_difficulty(self, difficulty):
        return [q for q in self.questions if q.difficulty == difficulty]

    def get_random(self, difficulty):
        filtered = self.get_by_difficulty(difficulty)
        if filtered:
            return random.choice(filtered)
        # fallback if no question of that difficulty
        return random.choice(self.questions)


# ===============================
# ATTEMPT RECORD
# ===============================

class Attempt:
    def __init__(self, question, user_answer, correct):
        self.question = question
        self.user_answer = user_answer
        self.correct = correct



# QUIZ ENGINE (ADAPTIVE)


class Quiz:
    def __init__(self, qbank, num_questions=5):
        self.qbank = qbank
        self.num_questions = num_questions
        self.attempts = []
        self.current_difficulty = 2  # Start at medium

    def choose_question(self):
        return self.qbank.get_random(self.current_difficulty)

    def record_attempt(self, question, user_answer):
        correct = question.check_answer(user_answer)
        self.attempts.append(Attempt(question, user_answer, correct))

        # ADAPT DIFFICULTY
        if correct:
            self.current_difficulty = min(3, self.current_difficulty + 1)
        else:
            self.current_difficulty = max(1, self.current_difficulty - 1)

        return correct

    def run(self):
        print("\n=== Starting Adaptive Quiz ===\n")

        for _ in range(self.num_questions):
            q = self.choose_question()
            q.ask()
            answer = input("Your Answer: ")

            if self.record_attempt(q, answer):
                print("Correct!\n")
            else:
                print("Incorrect.\n")

        self.show_results()

    def show_results(self):
        score = sum(a.correct for a in self.attempts)
        print("\n=== QUIZ RESULTS ===")
        print(f"Score: {score}/{self.num_questions}")

        # Topic breakdown
        topic_stats = {}
        for a in self.attempts:
            t = a.question.topic
            topic_stats.setdefault(t, {"correct": 0, "total": 0})
            topic_stats[t]["total"] += 1
            if a.correct:
                topic_stats[t]["correct"] += 1

        print("\nTopic Breakdown:")
        for topic, data in topic_stats.items():
            print(f" - {topic}: {data['correct']}/{data['total']} correct")

        print("\n======================\n")


# ===============================
# SAMPLE DEMO SETUP
# ===============================

if __name__ == "__main__":
    qbank = QuestionBank()

    # Add MCQs
    qbank.add(MCQ("Q1", "Capital of France?", 
                  ["Paris", "Rome", "Berlin"], 
                  answer=1, difficulty=1, topic="Geography"))

    qbank.add(MCQ("Q2", "2 + 2 = ?", 
                  ["3", "4", "5"], 
                  answer=2, difficulty=1, topic="Math"))

    # Short Answer
    qbank.add(ShortAnswer("Q3", "Who wrote 'Romeo & Juliet'?", 
                          "Shakespeare", difficulty=2, topic="Literature"))

    # Numeric
    qbank.add(Numeric("Q4", "Square root of 81?", 
                      9, difficulty=3, topic="Math"))

    qbank.add(Numeric("Q5", "How many continents?", 
                      7, difficulty=2, topic="Geography"))

    # Start quiz
    quiz = Quiz(qbank, num_questions=5)
    quiz.run()
