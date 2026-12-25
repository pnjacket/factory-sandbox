# Evidence: farewell(name)

```
$ python3 -m unittest discover -s tests -t . -v
test_farewell (tests.test_greet.GreetTest.test_farewell) ... ok
test_greet (tests.test_greet.GreetTest.test_greet) ... ok
...
Ran 6 tests in 0.518s
OK

$ python3 -m doctest -v greet.py
1 test in 3 items.
1 passed.
Test passed.
```
