# src/wallet.py

class Wallet:
    def __init__(self, owner, balance=0):
        if not isinstance(owner, str) or not owner:
            raise ValueError("Owner harus berupa string dan tidak kosong")
        if not isinstance(balance, (int, float)) or balance < 0:
            raise ValueError("Saldo awal harus berupa angka >= 0")
        self.owner = owner
        self.balance = balance
        print(f"Berhasil membuat wallet {owner}")

    def top_up(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Jumlah top up harus berupa angka")
        if amount <= 0:
            raise ValueError("Jumlah top up harus lebih dari 0")
        self.balance += amount
        print(f"Berhasil top up wallet {self.owner} sebesar {amount}")
        return self.balance
    
    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Jumlah penarikan harus berupa angka")
        if amount <= 0:
            raise ValueError("Jumlah penarikan harus lebih dari 0")
        if amount > self.balance:
            raise ValueError("Saldo tidak cukup")
        self.balance -= amount
        print(f"Berhasil withdraw wallet {self.owner} sebesar {amount}, sisa saldo saat ini adalah {self.balance}")
        return self.balance

    def transfer(self, target_wallet, amount):
        if not isinstance(target_wallet, Wallet):
            raise TypeError("Target transfer harus berupa objek Wallet")
        if target_wallet is self:
            raise ValueError("Tidak dapat transfer ke diri sendiri")
        if amount <= 0:
            raise ValueError("Jumlah transfer harus lebih dari 0")
        if amount > self.balance:
            raise ValueError("Saldo tidak cukup untuk transfer")

        self.balance -= amount
        target_wallet.top_up(amount)
        print(f"Berhasil transfer dari wallet {self.owner} ke wallet {target_wallet.owner} sebesar {amount}")
        return True

    def get_balance(self):
        return self.balance