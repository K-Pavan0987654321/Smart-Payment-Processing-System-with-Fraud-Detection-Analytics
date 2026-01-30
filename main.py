from factory import PaymentFactory
from fraud import is_fraud
from analytics import log_transaction, show_report

def recommend_payment(amount):
    """
    Recommends payment method based on amount:
    <1000 → upi
    <5000 → card
    ≥5000 → net banking
    """
    if amount < 1000:
        return "upi"
    elif amount < 5000:
        return "card"
    else:
        return "net"


def main():
    # Step 1: Take user input
    try:
        amount = int(input("Enter payment amount: "))
        if amount <= 0:
            print("Amount must be greater than 0")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    # Step 2: Fraud check
    if is_fraud(amount):
        print("⚠️ Transaction blocked due to suspected fraud")
        return

    # Step 3: Recommend payment method
    method = recommend_payment(amount)
    print(f"Recommended payment method: {method}")

    # Step 4: Create payment object using Factory
    payment = PaymentFactory.get_payment(method)

    # Step 5: Execute payment (Always SUCCESS)
    status = payment.pay(amount)
    print("Transaction status:", status)

    # Step 6: Log transaction
    log_transaction(method, amount, status)

    # Step 7: Show analytics report
    show_report()


if __name__ == "__main__":
    main()
