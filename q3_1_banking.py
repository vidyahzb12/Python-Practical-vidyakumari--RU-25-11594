# Name: Your Name | Roll No: Your RollNo | Unit: 3 | Question: 3.1
# Multi-Account Banking Application
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0          # percent
    OVERDRAFT_LIMIT = 0

    def __init__(self, acc_no, holder, balance=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be exactly 8 digits")
        self._acc_no = acc_no            # protected
        self.holder = holder
        self.__balance = float(balance)  # private
        self.history = [f"Account opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def acc_no(self): return self._acc_no

    @property
    def balance(self): return self.__balance

    def deposit(self, amt):
        if amt <= 0: raise ValueError("Deposit must be positive")
        self.__balance += amt
        self.history.append(f"Deposit +{amt:.2f}")

    def withdraw(self, amt):
        if amt <= 0: raise ValueError("Withdrawal must be positive")
        if amt > self.__balance + BankAccount.OVERDRAFT_LIMIT:
            raise ValueError("Insufficient funds (overdraft protection)")
        self.__balance -= amt
        self.history.append(f"Withdraw -{amt:.2f}")

    def transfer(self, other, amt):
        self.withdraw(amt)
        other.deposit(amt)
        self.history[-1] = f"Transfer -{amt:.2f} to {other.acc_no}"
        other.history[-1] = f"Transfer +{amt:.2f} from {self.acc_no}"

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.deposit(interest)
        self.history[-1] = f"Interest +{interest:.2f}"

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(n):
        return isinstance(n, str) and n.isdigit() and len(n) == 8

    def __str__(self):
        return f"[{self._acc_no}] {self.holder:<10} Balance: {self.__balance:,.2f}"


accounts = {}


def get(prompt):
    acc = accounts.get(input(prompt).strip())
    if acc is None: raise KeyError("Account not found")
    return acc


MENU = """
1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Change interest rate
8 Apply interest   9 Bank summary   0 Exit"""
while True:
    print(MENU)
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            no, nm = input("8-digit account no: ").strip(), input("Holder name: ")
            accounts[no] = BankAccount(no, nm, float(input("Opening balance: ")))
            print("Account created.")
        elif ch == "2":
            get("Account no: ").deposit(float(input("Amount: "))); print("Done.")
        elif ch == "3":
            get("Account no: ").withdraw(float(input("Amount: "))); print("Done.")
        elif ch == "4":
            src, dst = get("From account: "), get("To account: ")
            src.transfer(dst, float(input("Amount: "))); print("Transferred.")
        elif ch == "5":
            print(get("Account no: "))
        elif ch == "6":
            for h in get("Account no: ").history: print(" -", h)
        elif ch == "7":
            BankAccount.set_interest_rate(float(input("New rate %: "))); print("Rate updated.")
        elif ch == "8":
            for a in accounts.values(): a.add_interest()
            print("Interest applied.")
        elif ch == "9":
            print(f"Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
            for a in accounts.values(): print(" ", a)
        elif ch == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
