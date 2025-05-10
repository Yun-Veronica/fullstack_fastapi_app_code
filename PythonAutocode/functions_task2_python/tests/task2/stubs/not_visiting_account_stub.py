from functions.task2.account import Account


class NotVisitingAccountStub(Account):

    def is_registered(self):
        return True

    def get_visit_number(self):
        return 0

    def get_all_reviews(self):
        return None
