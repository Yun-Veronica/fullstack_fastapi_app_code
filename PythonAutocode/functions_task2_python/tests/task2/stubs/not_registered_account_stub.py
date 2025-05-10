from functions.task2.account import Account


class NotRegisteredAccountStub(Account):

    def is_registered(self):
        return False

    def get_visit_number(self):
        return 1

    def get_all_reviews(self):
        return None
