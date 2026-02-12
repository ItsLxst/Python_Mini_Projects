from qst_model import Question
from qst_data import question_data
from quiz_brain import QuizBrain

qst_bank = []
for item in question_data:
    qst_text = item["text"]
    qst_answer = item["answer"]
    new_qst = Question(qst_text, qst_answer)
    qst_bank.append(new_qst)

quiz = QuizBrain(qst_bank)

while quiz.still_has_questions():
    quiz.next_question()

print("You've completed the quiz.")
print(f"Your final score was: {quiz.score}/{quiz.q_num}.")