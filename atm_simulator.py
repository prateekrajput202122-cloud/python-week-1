"""
Week 1 Mini Project: Simple ATM Simulator
- PIN-based login (3 attempts)
- Check balance, deposit, withdraw
- One function per operation
"""

CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3


def login():
    for attempt in range(1, MAX_ATTEMPTS + 1):
        pin = input("Enter your 4-digit PIN: ").strip()
        if pin == CORRECT_PIN:
            print("Login successful!\n")
            return True
        print(f"Wrong PIN. Attempts left: {MAX_ATTEMPTS - attempt}")
    print("Too many failed attempts. Card blocked.")
    return False


def check_balance(balance):
    print(f"Current balance: ₹{balance:.2f}")


def deposit(balance):
    try:
        amount = float(input("Enter amount to deposit: "))
    except ValueError:
        print("Please enter a valid number.")
        return balance
    if amount <= 0:
        print("Amount must be greater than 0.")
        return balance
    balance += amount
    print(f"₹{amount:.2f} deposited successfully.")
    return balance


def withdraw(balance):
    try:
        amount = float(input("Enter amount to withdraw: "))
    except ValueError:
        print("Please enter a valid number.")
        return balance
    if amount <= 0:
        print("Amount must be greater than 0.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print(f"Please collect your cash: ₹{amount:.2f}")
    return balance


def main():
    balance = 5000.0
    print("===== WELCOME TO PYTHON BANK ATM =====")
    if not login():
        return

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        elif choice == "4":
            print("Thank you for using our ATM. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
