# Spec: greetings by time of day

`greet()` should be able to say good morning / afternoon / evening / night, and the HTTP
server should expose it.

## Requirements

1. Library: `greet(name, hour=None)` in `greet.py`.
   - `hour=None` returns `"Hello, {name}!"`, exactly as today.
   - With an hour:

     | Hours          | Greeting                  |
     |----------------|---------------------------|
     | 5–11           | `"Good morning, {name}!"`   |
     | 12–17          | `"Good afternoon, {name}!"` |
     | 18–21          | `"Good evening, {name}!"`   |
     | 22–23 and 0–4  | `"Good night, {name}!"`     |

   - An hour that is not a whole number from 0 to 23 raises `ValueError`. A `bool` also raises
     `ValueError`.
2. HTTP: a new endpoint, `GET /greet?name=NAME&hour=H`.
   - Returns 200, `text/plain`, with the body `greet(NAME, H)` followed by a newline.
   - `name` defaults to `staging`.
   - Without `hour`, the server uses the current UTC hour.
   - An `hour` that is empty, not a number, or outside 0–23 returns 400.
   - `GET /`, `/readme` and `/healthz` do not change.
3. The README documents both the `hour` parameter and `GET /greet`.

## Constraints

- Standard library only: no new dependencies and no timezone data.
- English only. The multi-language work in `specs/greeting-cli.md` is separate.
- Do not change CI, the Dockerfile, deploy files or `.factory.yml`.

## Issues

1. Add an optional `hour` parameter to `greet()`.
2. Add the `GET /greet` endpoint (depends on 1).
3. Document time-of-day greetings in the README (depends on 1 and 2).
