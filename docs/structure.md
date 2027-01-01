# Structure

`greet.py` holds the greeting functions, and `server.py` is a small HTTP service that serves a greeting, the README and a health check. The `tests/` directory has the unit tests for both, and the `Dockerfile` and `deploy/staging/` build and deploy the service.

`README.md` explains how to use and test the code, `docs/` has one short page per topic, and `specs/` holds the specification of the greeting command. `.github/workflows/` defines CI and the image build, and `.factory.yml` holds the settings of the software factory.
