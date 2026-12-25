# factory-sandbox

Throwaway repo for exercising the software factory (Phase 4 onward). Safe to break.

The project needs only the Python standard library, so there are no packages to install.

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

## Running the server locally

Start `server.py` from the repository root (standard library only):

```
python3 server.py
```

It listens on port 8080 on all interfaces; set `PORT` to use another port, and `APP_VERSION` to change the version it reports (default `dev`). It answers:

- `GET /`: the greeting and the running version
- `GET /readme`: this README
- `GET /healthz`: `ok` when healthy

Any other path gets a 404. Example, from a second terminal:

```
$ curl localhost:8080/
Hello, staging!
version dev
```

## Staging

Every change merged to `main` is deployed to the factory staging namespace. `GET /readme` on the staging service returns this README.

Staging fetches this repo with a one-hour, read-only GitHub App token that the factory renews.
