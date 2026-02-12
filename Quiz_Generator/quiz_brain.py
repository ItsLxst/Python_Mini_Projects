class QuizBrain:

    def __init__(self, q_list):
        self.q_num = 0
        self.score = 0
        self.q_list = q_list

    def still_has_questions(self):
        return self.q_num < len(self.q_list)

    def next_question(self):
        self.current_qst = self.q_list[self.q_num]
        self.q_num += 1
        user_answer = input(f"Q.{self.q_num}: {self.current_qst.text} (True/False): ")
        self.check_answer(user_answer, self.current_qst.answer)

    def check_answer(self, user_answer, c_answer):
        if user_answer.lower() == c_answer.lower():
            self.score += 1
            print("You got it right!")
        else:
            print("That's wrong.")
        print(f"The correct answer was: {c_answer}.")
        print(f"Your current score is: {self.score}/{self.q_num}.\n")