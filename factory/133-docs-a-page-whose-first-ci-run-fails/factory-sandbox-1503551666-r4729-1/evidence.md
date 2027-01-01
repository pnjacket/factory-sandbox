Command: grep -q "^Checked by CI$" docs/ci-once.md && echo ok
Output: ok
CI failed only on this step; unit tests (14) passed in CI log. No code changed, tests not rerun.
