import pytest

from main import BankAccount

class TestBankAccount:
    @pytest.fixture
    def account(self):
        return BankAccount()

    def test_deposit(self, account):
        assert account.deposit(22) == 22
        assert account.deposit(33) == 55
        assert account.deposit(44) == 99

    def test_withdraw(self, account):
        assert account.deposit(22) == 22
        assert account.deposit(33) == 55
        assert account.deposit(44) == 99

        assert account.withdraw(9) == 90
        assert account.withdraw(90) == 0

        with pytest.raises(ValueError, match="Недостаточно средств на счете"):
            account.withdraw(90)


    def test_get_balance(self, account):
        assert account.deposit(22) == 22
        assert account.get_balance() == 22
        assert account.deposit(33) == 55
        assert account.get_balance() == 55
        assert account.deposit(44) == 99
        assert account.get_balance() == 99

        assert account.withdraw(9) == 90
        assert account.get_balance() == 90
        assert account.withdraw(90) == 0
        assert account.get_balance() == 0

        with pytest.raises(ValueError, match="Недостаточно средств на счете"):
            account.withdraw(90)
        assert account.get_balance() == 0