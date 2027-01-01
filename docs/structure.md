# Structure

`greet.py` holds the greeting functions, and `server.py` is a small HTTP service that serves a greeting, the README and a health check. The `tests/` directory has the unit tests for both, and the `Dockerfile` and `deploy/staging/` build and deploy the service.

`README.md` explains how to use and test the code, `specs/` holds the specification of the greeting command, and `.github/workflows/` and `.factory.yml` hold the CI, image build, PR labelling and factory settings.
