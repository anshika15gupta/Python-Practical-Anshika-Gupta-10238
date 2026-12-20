# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0):
        self._acc_no = acc_no               # protected
        self.holder = holder
        self.__balance = balance            # private
        self.history = [f"Account opened with {balance}"]
        BankAccount.total_accounts += 1

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amt):
        if amt <= 0:
            print("Deposit must be positive.")
            return
        self.__balance += amt
        self.history.append(f"Deposited {amt}")

    def withdraw(self, amt):
        if amt <= 0:
            print("Amount must be positive.")
        elif amt > self.__balance:          # overdraft protection
            print("Insufficient funds! Overdraft not allowed.")
        else:
            self.__balance -= amt
            self.history.append(f"Withdrew {amt}")

    def transfer(self, other, amt):
        if amt > 0 and amt <= self.__balance:
            self.__balance -= amt
            other._BankAccount__balance += amt
            self.history.append(f"Transferred {amt} to {other.acc_no}")
            other.history.append(f"Received {amt} from {self.acc_no}")
        else:
            print("Transfer failed: invalid amount or insufficient funds.")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

accounts = {}

def find(prompt):
    acc = accounts.get(input(prompt))
    if not acc:
        print("Account not found.")
    return acc

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.History 7.Set interest 8.Exit")
    ch = input("Choice: ")
    if ch == "1":
        no = input("Account no (6 digits): ")
        if not BankAccount.validate_acc_no(no) or no in accounts:
            print("Invalid or duplicate account number.")
        else:
            accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")))
            print("Account created. Total accounts:", BankAccount.total_accounts)
    elif ch in ("2", "3", "5", "6"):
        acc = find("Account no: ")
        if acc:
            if ch == "2": acc.deposit(float(input("Amount: ")))
            elif ch == "3": acc.withdraw(float(input("Amount: ")))
            elif ch == "5": print("Balance:", acc.get_balance(), "| Interest rate:", BankAccount.interest_rate, "%")
            else: print(*acc.history, sep="\n")
    elif ch == "4":
        src, dst = find("From account: "), find("To account: ")
        if src and dst:
            src.transfer(dst, float(input("Amount: ")))
    elif ch == "7":
        BankAccount.set_interest_rate(float(input("New rate %: ")))
    elif ch == "8":
        break
    else:
        print("Invalid choice")
