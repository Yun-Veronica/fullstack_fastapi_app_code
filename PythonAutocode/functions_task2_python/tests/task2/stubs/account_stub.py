from functions.task2.account import Account


class AccountStub(Account):

    reviews: list

    def __init__(self, reviews):
        self.reviews = reviews

    def is_registered(self):
        return True

    def get_visit_number(self):
        return 1

    def get_all_reviews(self):
        return self.reviews
