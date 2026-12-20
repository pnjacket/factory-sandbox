# factory-sandbox

Throwaway repo for exercising the software factory (Phase 4 onward). Safe to break.

Run the tests: `python3 -m unittest discover -s tests -t .`

## Usage

```python
from greet import greet

print(greet("Ada"))
```

Output:

```
Hello, Ada!
```

To say goodbye:

```python
from greet import farewell

print(farewell("Ada"))
```

Output:

```
See you later, Ada!
```

## Staging

Every change merged to `main` is deployed to the factory staging namespace. `GET /readme` on the staging service returns this README.

Staging fetches this repo with a one-hour, read-only GitHub App token that the factory renews.
