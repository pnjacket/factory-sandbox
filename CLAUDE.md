# factory-sandbox

Tiny Python (standard library only, no dependencies) pilot repo for the software factory: `greet.py` holds greeting functions and `where()`; `server.py` is an HTTP service (`/`, `/readme`, `/healthz`, else 404) deployed to staging.

## Layout
- `greet.py`, `server.py`: the program (the Dockerfile copies only these and `README.md`)
- `tests/`: unittest tests (`test_greet.py`, `test_server.py`; the server tests use an ephemeral local port)
- `docs/`, `specs/`: greeting docs and specs; `deploy/staging`: Helm chart that Flux deploys to staging
- `.github/workflows/ci.yml`: runs the tests on PRs and main; `.factory.yml`: factory config

## Commands
- Setup/build: none (Python 3, no packages)
- Test (all): `python3 -m unittest discover -s tests -t .`
- Run: `python3 server.py` (env `PORT`, default 8080; `APP_VERSION`, default `dev`)
- Lint: none configured

## Conventions
- Greeting functions take `name`, return a string, and carry a doctest example; see the `greeting-style` skill in `.claude/skills` and `docs/greetings.md`.
- New behaviour gets a test in `tests/`; tests must not need network (beyond localhost), clock or order.

## Do not change lightly
- Exact greeting strings and the server's response bodies/paths: staging and tests depend on them.
- `.github/workflows/ci.yml` (required check; contains a fix-loop fixture), `.factory.yml`, `Dockerfile`, `deploy/`.
