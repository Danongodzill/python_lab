class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка: некоректна сума поповнення ({amount})")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: некоректна сума зняття ({amount})")
            return
        if amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
            return
        self.balance -= amount

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


acc_ivan = BankAccount("Ivan", 1000)
acc_olha = BankAccount("Olha", 700)

acc_ivan.deposit(500)
acc_ivan.withdraw(300)
acc_ivan.withdraw(2000)
acc_ivan.deposit(-100)

acc_olha.withdraw(200)
acc_olha.deposit(100)
acc_olha.withdraw(0)
acc_olha.withdraw(1000)

acc_ivan.info()
acc_olha.info()
