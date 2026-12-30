# Evidence
- With greet.py from origin/main: `python3 -m unittest tests.test_greet` -> ImportError (get_well missing), fails.
- With the change: `python3 -m unittest tests.test_greet` -> `Ran 10 tests ... OK`.
- `python3 -m doctest greet.py` -> no output (doctests pass).
- Only greet.py and tests/test_greet.py differ from origin/main.
