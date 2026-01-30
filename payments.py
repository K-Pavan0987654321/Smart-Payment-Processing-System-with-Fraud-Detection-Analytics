
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):
    def pay(self, amount):
        return "SUCCESS"

class UPI(Payment):
    def pay(self, amount):
        return "SUCCESS"

class NetBanking(Payment):
    def pay(self, amount):
        return "SUCCESS"
