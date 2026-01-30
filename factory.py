from payments import CreditCard, UPI, NetBanking

class PaymentFactory:
    @staticmethod
    def get_payment(method):
        if method == "card":
            return CreditCard()
        elif method == "upi":
            return UPI()
        elif method == "net":
            return NetBanking()
        else:
            return None
