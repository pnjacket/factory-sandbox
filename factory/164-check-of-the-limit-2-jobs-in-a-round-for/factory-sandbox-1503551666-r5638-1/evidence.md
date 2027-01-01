# Evidence

git diff --stat:
 .factory.yml | 2 ++
 1 file changed, 2 insertions(+)

diff --git a/.factory.yml b/.factory.yml
index 790258d..1ba316b 100644
--- a/.factory.yml
+++ b/.factory.yml
@@ -7,6 +7,8 @@ commands:
 timeout_minutes: 30
 max_diff_lines: 600
 max_fix_attempts: 2
+graph_limits:              # for the check of the limit, for now; removed again afterwards
+  job_starts: 2
 evidence:
   required: true
 low_risk_paths:            # set at the owner's direction, 2026-12-19
