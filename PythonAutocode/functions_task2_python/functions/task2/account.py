from functions.task2.thirdparty.level import Level
from functions.task2.thirdparty.not_active_user_exception import NotActiveUserException
from functions.task2.thirdparty.user import User


class Account(User):
    level_map = dict()

    def get_activity_level(self):
        self.validate_account_activity()
        review_answers_amount = self.get_review_answers_amount()
        return self.get_level_by_reviews(review_answers_amount)

    def validate_account_activity(self):
        if not self.is_account_active():
            raise NotActiveUserException()

    def is_account_active(self):
        return self.is_registered() and self.get_visit_number() > 0

    def get_level_by_reviews(self, review_answers):
        for threshold in sorted(self.level_map.keys(), reverse=True):
            if review_answers >= threshold:
                return self.level_map.get(threshold)
        return Level.default_level()

    def get_review_answers_amount(self):
        review_answers = 0
        for review in self.get_all_reviews():
            review_answers += len(review.get_answers())
        return review_answers
