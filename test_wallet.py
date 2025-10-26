# tests/test_wallet.py
import pytest
from wallet import Wallet

@pytest.fixture
def wallet_A():
    return Wallet("Azizi", 100)

@pytest.fixture
def wallet_B():
    return Wallet("Budi", 50)

# --- Test top_up() ---
def test_top_up_valid(wallet_A):
    assert wallet_A.top_up(50) == 150

def test_top_up_zero(wallet_A):
    with pytest.raises(ValueError):
        wallet_A.top_up(0)

def test_top_up_negative(wallet_A):
    with pytest.raises(ValueError):
        wallet_A.top_up(-10)

def test_top_up_invalid_type(wallet_A):
    with pytest.raises(TypeError):
        wallet_A.top_up("100")

# --- Test withdraw() ---
def test_withdraw_valid(wallet_A):
    assert wallet_A.withdraw(50) == 50

def test_withdraw_insufficient_balance(wallet_A):
    with pytest.raises(ValueError):
        wallet_A.withdraw(200)

def test_withdraw_negative(wallet_A):
    with pytest.raises(ValueError):
        wallet_A.withdraw(-20)

def test_withdraw_all(wallet_A):
    assert wallet_A.withdraw(100) == 0

def test_withdraw_float(wallet_A):
    assert wallet_A.withdraw(50.5) == pytest.approx(49.5)

# --- Test transfer() ---
def test_transfer_valid(wallet_A, wallet_B):
    wallet_A.transfer(wallet_B, 20)
    assert wallet_A.get_balance() == 80
    assert wallet_B.get_balance() == 70

def test_transfer_invalid_target(wallet_A):
    with pytest.raises(TypeError):
        wallet_A.transfer(None, 10)

def test_transfer_insufficient(wallet_A, wallet_B):
    with pytest.raises(ValueError):
        wallet_A.transfer(wallet_B, 200)

def test_transfer_negative(wallet_A, wallet_B):
    with pytest.raises(ValueError):
        wallet_A.transfer(wallet_B, -50)

def test_transfer_self(wallet_A):
    with pytest.raises(ValueError):
        wallet_A.transfer(wallet_A, 10)

# --- Test get_balance() ---
def test_get_balance_after_operations(wallet_A, wallet_B):
    wallet_A.top_up(50)
    wallet_A.withdraw(30)
    wallet_A.transfer(wallet_B, 20)
    assert wallet_A.get_balance() == 100
    assert wallet_B.get_balance() == 70
