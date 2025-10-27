# Buat venv
python -m venv venv

# Aktivasi venv (Windows)
venv\Scripts\activate

# Aktivasi venv (Mac/Linux)
source venv/bin/activate

# Jalankan test
python -m unittest discover -s unittest_test -p "test_*.py" -v

# Jalankan test dari pytest
pytest -v