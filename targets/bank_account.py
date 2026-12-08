"""A small stateful class: a bank account with an overdraft limit."""


class InsufficientFunds(Exception):
    """Raised when a withdrawal would exceed balance plus overdraft limit."""


class BankAccount:
    """Bank account holding a balance in dollars.

    - deposit(amount): amount must be > 0, returns the new balance.
    - withdraw(amount): amount must be > 0; the balance may go negative
      down to -overdraft_limit, otherwise InsufficientFunds is raised.
    - transfer(other, amount): withdraw from self, deposit into other.
    - apply_interest(rate): adds balance * rate only when balance > 0;
      rate must be between 0 and 1 inclusive.
    """

    def __init__(self, owner: str, balance: float = 0.0, overdraft_limit: float = 0.0):
        if overdraft_limit < 0:
            raise ValueError("overdraft_limit must be >= 0")
        self.owner = owner
        self.balance = balance
        self.overdraft_limit = overdraft_limit

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance + self.overdraft_limit:
            raise InsufficientFunds(f"cannot withdraw {amount}")
        self.balance -= amount
        return self.balance

    def transfer(self, other: "BankAccount", amount: float) -> None:
        self.withdraw(amount)
        other.deposit(amount)

    def apply_interest(self, rate: float) -> float:
        if rate < 0 or rate > 1:
            raise ValueError("rate must be between 0 and 1")
        if self.balance > 0:
            self.balance += self.balance * rate
        return self.balance
