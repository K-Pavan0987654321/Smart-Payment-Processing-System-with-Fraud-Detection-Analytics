
transactions = []

def log_transaction(method, amount, status):
    transactions.append((method, amount, status))


def show_report():
    print("\n--- PAYMENT ANALYTICS ---")
    for t in transactions:
        print(t)
