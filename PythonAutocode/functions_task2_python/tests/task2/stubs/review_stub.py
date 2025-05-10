from functions.task2.thirdparty.answer import Answer
from functions.task2.thirdparty.review import Review


class ReviewStub(Review):

    def __init__(self, answers):
        self.answers = answers

    def get_answers(self):
        return [Answer] * self.answers
