# Evidence

Only .github/workflows/ci.yml changed (workflow file, applied by the owner's decision r286). No code changed, so no tests were run.

$ git diff origin/main...HEAD --stat
 .github/workflows/ci.yml | 18 +-----------------
 1 file changed, 1 insertion(+), 17 deletions(-)

$ git status --short
(clean)
