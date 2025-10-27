import unittest
from unittest.mock import patch
from wallet import Wallet

class TestWallet(unittest.TestCase):

    def setUp(self):
        self.wallet_A = Wallet("Alice", 100)
        self.wallet_B = Wallet("Bob", 50)

    # --- Test top_up() ---
    def test_top_up_valid(self):
        result = self.wallet_A.top_up(50)
        self.assertEqual(result, 150)
        self.assertEqual(self.wallet_A.get_balance(), 150)

    def test_top_up_zero(self):
        with self.assertRaises(ValueError):
            self.wallet_A.top_up(0)

    def test_top_up_negative(self):
        with self.assertRaises(ValueError):
            self.wallet_A.top_up(-10)

    def test_top_up_invalid_type(self):
        with self.assertRaises(TypeError):
            self.wallet_A.top_up("100")

    # --- Test withdraw() ---
    def test_withdraw_valid(self):
        new_balance = self.wallet_A.withdraw(40)
        self.assertEqual(new_balance, 60)
        self.assertEqual(self.wallet_A.get_balance(), 60)

    def test_withdraw_insufficient_balance(self):
        with self.assertRaises(ValueError):
            self.wallet_A.withdraw(200)

    def test_withdraw_negative(self):
        with self.assertRaises(ValueError):
            self.wallet_A.withdraw(-50)

    def test_withdraw_zero(self):
        with self.assertRaises(ValueError):
            self.wallet_A.withdraw(0)

    def test_withdraw_invalid_type_str(self):
        with self.assertRaises(TypeError):
            self.wallet_A.withdraw("100")

    def test_withdraw_invalid_type_list(self):
        with self.assertRaises(TypeError):
            self.wallet_A.withdraw([50])

    def test_withdraw_all_balance(self):
        new_balance = self.wallet_A.withdraw(100)
        self.assertEqual(new_balance, 0)
        self.assertEqual(self.wallet_A.get_balance(), 0)

    def test_withdraw_float(self):
        new_balance = self.wallet_A.withdraw(50.5)
        self.assertAlmostEqual(new_balance, 49.5)
        self.assertAlmostEqual(self.wallet_A.get_balance(), 49.5)

    # --- Test transfer() ---
    def test_transfer_valid(self):
        self.wallet_A.transfer(self.wallet_B, 20)
        self.assertEqual(self.wallet_A.get_balance(), 80)
        self.assertEqual(self.wallet_B.get_balance(), 70)

    def test_transfer_invalid_target(self):
        with self.assertRaises(TypeError):
            self.wallet_A.transfer(None, 10)

    def test_transfer_insufficient(self):
        with self.assertRaises(ValueError):
            self.wallet_A.transfer(self.wallet_B, 200)

    def test_transfer_self(self):
        with self.assertRaises(ValueError):
            self.wallet_A.transfer(self.wallet_A, 10)

    def test_transfer_negative(self):
        with self.assertRaises(ValueError):
            self.wallet_A.transfer(self.wallet_B, -50)

    # --- Test get_balance() ---
    def test_get_balance_after_operations(self):
        self.wallet_A.top_up(50)
        self.wallet_A.withdraw(30)
        self.wallet_A.transfer(self.wallet_B, 20)
        self.assertEqual(self.wallet_A.get_balance(), 100)
        self.assertEqual(self.wallet_B.get_balance(), 70)


if __name__ == '__main__':
    unittest.main()
