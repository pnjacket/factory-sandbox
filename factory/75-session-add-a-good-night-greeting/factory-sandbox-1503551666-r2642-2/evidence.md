# Evidence: add good_night greeting

```
$ python3 -m unittest discover -s tests -t . -v
test_farewell (tests.test_greet.GreetTest.test_farewell) ... ok
test_good_night (tests.test_greet.GreetTest.test_good_night) ... ok
test_greet (tests.test_greet.GreetTest.test_greet) ... ok
test_thanks (tests.test_greet.GreetTest.test_thanks) ... ok
test_welcome (tests.test_greet.GreetTest.test_welcome) ... ok
test_where (tests.test_greet.GreetTest.test_where) ... ok
test_healthz (tests.test_server.ServerTest.test_healthz) ... ok
test_readme (tests.test_server.ServerTest.test_readme) ... ok
test_root_greets (tests.test_server.ServerTest.test_root_greets) ... ok
test_unknown_path (tests.test_server.ServerTest.test_unknown_path) ... /usr/local/share/mise/installs/python/3.15.3/lib/python3.15/tempfile.py:538: ResourceWarning: Implicitly cleaning up <HTTPError 404: 'Not Found'>
Ran 10 tests in 0.543s
OK

$ python3 -m doctest -v greet.py | tail -3
5 tests in 7 items.
5 passed.
Test passed.

$ python3 -c "from greet import good_night; print(good_night(\"Ada\"))"
Good night, Ada!
```
