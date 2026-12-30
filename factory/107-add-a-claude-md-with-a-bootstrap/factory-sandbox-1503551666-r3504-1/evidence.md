## Evidence
$ python3 -m unittest discover -s tests -t .
Ran 22 tests in 0.530s
OK
$ python3 -m doctest greet.py (no output = pass)
$ PORT=8099 python3 server.py; curl localhost:8099/
Hi there, staging!!
version dev
