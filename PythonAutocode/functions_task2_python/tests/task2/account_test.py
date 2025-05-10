import unittest

import pytest

from functions.task2.thirdparty.level import Level
from tests.task2.stubs.account_stub import AccountStub
from functions.task2.thirdparty.not_active_user_exception import NotActiveUserException
from tests.task2.stubs.not_registered_account_stub import NotRegisteredAccountStub
from tests.task2.stubs.not_visiting_account_stub import NotVisitingAccountStub
from tests.task2.stubs.review_stub import ReviewStub


class AccountTest(unittest.TestCase):
    level_map = dict()
    level_map[10] = Level("1")
    level_map[30] = Level("2")

    def test_should_throw_exception_when_account_is_not_registered(self):
        account_stub = NotRegisteredAccountStub()
        with pytest.raises(NotActiveUserException):
            account_stub.get_activity_level()

    def test_should_throw_exception_when_account_is_not_visiting(self):
        account_stub = NotVisitingAccountStub()
        with pytest.raises(NotActiveUserException):
            account_stub.get_activity_level()

    def test_should_get_default_level_when_there_are_no_answers(self):
        account_stub = AccountStub([ReviewStub(0)])
        assert Level.default_level() == account_stub.get_activity_level()

    def test_should_get_default_level_when_there_are_not_enough_answers(self):
        account_stub = AccountStub([ReviewStub(9)])
        assert Level.default_level() == account_stub.get_activity_level()

    def test_should_get_first_level_when_there_are_enough_answers(self):
        account_stub = AccountStub([ReviewStub(10)])
        account_stub.level_map = self.level_map
        assert Level("1") == account_stub.get_activity_level()

    def test_should_get_first_level_when_there_are_enough_sum_of_answers(self):
        account_stub = AccountStub([ReviewStub(5), ReviewStub(5)])
        account_stub.level_map = self.level_map
        assert Level("1") == account_stub.get_activity_level()

    def test_should_get_second_level_when_there_are_enough_answers(self):
        account_stub = AccountStub([ReviewStub(30)])
        account_stub.level_map = self.level_map
        assert Level("2") == account_stub.get_activity_level()


if __name__ == "__main__":
    unittest.main()
