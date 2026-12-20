# Spec: a local test flag for automated e2e tests

The instance has no password today. Add optional password protection, and a local test flag that sets the password to a known value, so e2e tests can start the instance and log in without a person.

## Requirements

1. **Optional HTTP Basic auth.** When `APP_PASSWORD` is set and non-empty, every endpoint except `/healthz` requires `Authorization: Basic …` with that password (the username is ignored; compare with `hmac.compare_digest`). Missing, wrong or malformed credentials get `401` with `WWW-Authenticate: Basic realm="factory-sandbox"`. When `APP_PASSWORD` is unset, behaviour is exactly as today, so staging stays unauthenticated and the Helm chart is unchanged. `/healthz` never requires auth, because the probes use it.
2. **`--local-test` flag.** `python3 server.py --local-test` (argparse) sets the password to the constant `LOCAL_TEST_PASSWORD = "local-test-password"` in `server.py`, overriding `APP_PASSWORD`, and prints a clear warning to stderr at startup naming test mode and the password. The configuration logic is a testable function (e.g. `configure(argv, environ)`). The Dockerfile `CMD` and the Helm chart do not pass the flag.
3. **e2e test.** `tests/test_e2e.py` starts `sys.executable server.py --local-test` as a subprocess on a free port (via `PORT`), waits up to about 10 s for `/healthz`, then checks:
   - `/` without credentials gives 401,
   - `/` with a wrong password gives 401,
   - `/` with `LOCAL_TEST_PASSWORD` gives 200 with the greeting,
   - `/healthz` without credentials gives 200.

   The subprocess is always stopped in teardown, even when a test fails. The test runs under the existing `python3 -m unittest discover -s tests -t .`.
4. Unit tests cover the auth cases and `configure()`. The README documents `APP_PASSWORD`, `--local-test` and the known password.

Standard library only. Do not change the Dockerfile, the Helm chart, CI or `.factory.yml`. Deliver as one pull request.

Out of scope: real staging credentials, and form or session login.
